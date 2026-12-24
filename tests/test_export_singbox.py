import http.server
import socket
import subprocess
import sys
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import export_singbox as esb  # noqa: E402


class TestShareLinkParsers(unittest.TestCase):
    def test_parse_vless_reality_and_ws(self):
        uri = (
            "vless://11111111-2222-3333-4444-555555555555@example.com:443"
            "?security=reality&sni=www.apple.com&fp=chrome&pbk=PUBKEY123&sid=abcd"
            "&type=ws&path=%2Fws&host=cdn.example.com&flow=xtls-rprx-vision#demo"
        )
        ob = esb.parse_vless(uri, "node1")
        self.assertIsNotNone(ob)
        self.assertEqual(ob["type"], "vless")
        self.assertEqual(ob["server"], "example.com")
        self.assertEqual(ob["server_port"], 443)
        self.assertEqual(ob["uuid"], "11111111-2222-3333-4444-555555555555")
        self.assertEqual(ob["flow"], "xtls-rprx-vision")
        self.assertEqual(ob["tls"]["reality"]["public_key"], "PUBKEY123")
        self.assertEqual(ob["tls"]["reality"]["short_id"], "abcd")
        self.assertEqual(ob["transport"]["type"], "ws")
        self.assertEqual(ob["transport"]["path"], "/ws")
        self.assertEqual(ob["transport"]["headers"]["Host"], "cdn.example.com")

    def test_parse_vmess(self):
        import base64
        import json

        payload = {
            "v": "2",
            "ps": "vm",
            "add": "1.2.3.4",
            "port": "8443",
            "id": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
            "aid": "0",
            "scy": "auto",
            "net": "ws",
            "host": "ws.example.com",
            "path": "/chat",
            "tls": "tls",
            "sni": "sni.example.com",
        }
        raw = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")
        ob = esb.parse_vmess(f"vmess://{raw}", "vm1")
        self.assertIsNotNone(ob)
        self.assertEqual(ob["type"], "vmess")
        self.assertEqual(ob["server"], "1.2.3.4")
        self.assertEqual(ob["server_port"], 8443)
        self.assertTrue(ob["tls"]["enabled"])
        self.assertEqual(ob["tls"]["server_name"], "sni.example.com")
        self.assertEqual(ob["transport"]["path"], "/chat")

    def test_parse_trojan(self):
        uri = "trojan://demo%21pass@trojan.example.com:443?sni=sni.test&type=ws&path=/t#tj"
        ob = esb.parse_trojan(uri, "tj1")
        self.assertIsNotNone(ob)
        self.assertEqual(ob["type"], "trojan")
        self.assertEqual(ob["password"], "demo!pass")
        self.assertEqual(ob["tls"]["server_name"], "sni.test")
        self.assertEqual(ob["transport"]["type"], "ws")

    def test_parse_ss_variants_and_ipv6_and_plugin_query(self):
        import base64

        userinfo = base64.urlsafe_b64encode(b"aes-128-gcm:my:pass").decode().rstrip("=")
        ob1 = esb.parse_ss(f"ss://{userinfo}@[2001:db8::1]:8388/?plugin=obfs-local#v6", "ss1")
        self.assertIsNotNone(ob1)
        self.assertEqual(ob1["server"], "2001:db8::1")
        self.assertEqual(ob1["server_port"], 8388)
        self.assertEqual(ob1["method"], "aes-128-gcm")
        self.assertEqual(ob1["password"], "my:pass")

        full = base64.urlsafe_b64encode(b"chacha20-ietf-poly1305:pw123@9.9.9.9:443").decode().rstrip("=")
        ob2 = esb.parse_ss(f"ss://{full}#ss2", "ss2")
        self.assertIsNotNone(ob2)
        self.assertEqual(ob2["server"], "9.9.9.9")
        self.assertEqual(ob2["server_port"], 443)

    def test_parse_hysteria2(self):
        uri = "hy2://pass123@hy.example.com:8443?sni=hy.sni&insecure=1&obfs=salamander&obfs-password=opw#h"
        ob = esb.parse_hysteria2(uri, "h1")
        self.assertIsNotNone(ob)
        self.assertEqual(ob["type"], "hysteria2")
        self.assertTrue(ob["tls"]["insecure"])
        self.assertEqual(ob["obfs"], {"type": "salamander", "password": "opw"})

    def test_parse_share_link_invalid(self):
        self.assertIsNone(esb.parse_share_link("http://example.com", "bad"))
        self.assertIsNone(esb.parse_share_link("", "bad"))


class TestProbeEngine(unittest.TestCase):
    def test_find_free_port_concurrent_unique(self):
        with ThreadPoolExecutor(max_workers=24) as ex:
            ports = list(ex.map(lambda _: esb.find_free_port(), range(24)))
        self.assertEqual(len(ports), len(set(ports)))

    def test_tcp_prefilter_outbounds(self):
        srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        srv.bind(("127.0.0.1", 0))
        srv.listen(5)
        open_port = srv.getsockname()[1]

        closed_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        closed_sock.bind(("127.0.0.1", 0))
        closed_port = closed_sock.getsockname()[1]
        closed_sock.close()

        try:
            obs = [
                {"type": "shadowsocks", "tag": "open", "server": "127.0.0.1", "server_port": open_port},
                {"type": "vless", "tag": "closed", "server": "127.0.0.1", "server_port": closed_port},
                {"type": "hysteria2", "tag": "udp_skip", "server": "127.0.0.1", "server_port": closed_port},
                {"type": "vmess", "tag": "bad_port", "server": "127.0.0.1", "server_port": 0},
            ]
            kept, failed = esb.tcp_prefilter_outbounds(obs, timeout=1.0, concurrency=8)
            self.assertEqual([o["tag"] for o in kept], ["open", "udp_skip"])
            self.assertEqual([o["tag"] for o, _ in failed], ["closed", "bad_port"])
            self.assertTrue(all(info["stage"] == "tcp_prefilter" for _, info in failed))
        finally:
            srv.close()

    def test_build_batch_probe_config_structure(self):
        obs = [
            {"type": "shadowsocks", "tag": "n1", "server": "1.1.1.1", "server_port": 443, "method": "aes-128-gcm", "password": "p"},
            {"type": "trojan", "tag": "n2", "server": "2.2.2.2", "server_port": 443, "password": "p"},
        ]
        cfg, entries = esb.build_batch_probe_config(obs, 19000)
        self.assertEqual(len(entries), 2)
        self.assertEqual(len(cfg["inbounds"][0]["users"]), 2)
        self.assertEqual(cfg["route"]["rules"][0], {"auth_user": ["p0"], "outbound": "p0"})
        self.assertEqual(cfg["route"]["rules"][1], {"auth_user": ["p1"], "outbound": "p1"})
        self.assertEqual(cfg["route"]["rules"][-1], {"action": "reject"})

    def test_batch_probe_bisects_invalid_config(self):
        obs = [
            {"type": "shadowsocks", "tag": "good1", "server": "1.1.1.1", "server_port": 443},
            {"type": "shadowsocks", "tag": "bad_cfg", "server": "2.2.2.2", "server_port": 443},
            {"type": "shadowsocks", "tag": "good2", "server": "3.3.3.3", "server_port": 443},
        ]

        def fake_check(_bin, cfg_path, timeout=15.0):
            txt = Path(cfg_path).read_text(encoding="utf-8")
            if "2.2.2.2" in txt:
                return False, "invalid outbound config"
            return True, ""

        class DummyProc:
            returncode = None

            def poll(self):
                return None

            def send_signal(self, _sig):
                self.returncode = 0

            def wait(self, timeout=None):
                return 0

        with mock.patch.object(esb, "singbox_check", side_effect=fake_check), \
             mock.patch.object(subprocess, "Popen", return_value=DummyProc()), \
             mock.patch.object(esb, "wait_port_ready", return_value=(True, "")), \
             mock.patch.object(esb, "_run_curl_probe", return_value=("204", "")):
            results = esb.singbox_batch_live_probe("/fake/sing-box", obs, workers=4)

        by_tag = {ob["tag"]: (ok, info["stage"]) for ok, ob, info in results}
        self.assertEqual(by_tag["good1"], (True, "live"))
        self.assertEqual(by_tag["bad_cfg"], (False, "check"))
        self.assertEqual(by_tag["good2"], (True, "live"))

    def test_real_singbox_batch_live_probe_integration(self):
        bin_path = esb.resolve_singbox_bin(None)
        if not bin_path:
            self.skipTest("sing-box binary not installed")

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                self.send_response(204)
                self.end_headers()

            def log_message(self, *args):
                pass

        srv = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        http_port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()

        closed = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        closed.bind(("127.0.0.1", 0))
        dead_port = closed.getsockname()[1]
        closed.close()

        try:
            obs = [
                {"type": "direct", "tag": "ok_direct"},
                {"type": "socks", "tag": "dead_socks", "server": "127.0.0.1", "server_port": dead_port},
            ]
            results = esb.singbox_batch_live_probe(
                bin_path,
                obs,
                test_url=f"http://127.0.0.1:{http_port}/generate_204",
                connect_timeout=3.0,
                max_time=5.0,
                workers=2,
            )
            by_tag = {ob["tag"]: (ok, info.get("http_code")) for ok, ob, info in results}
            self.assertEqual(by_tag["ok_direct"], (True, "204"))
            self.assertFalse(by_tag["dead_socks"][0])
        finally:
            srv.shutdown()
            srv.server_close()


if __name__ == "__main__":
    unittest.main()
