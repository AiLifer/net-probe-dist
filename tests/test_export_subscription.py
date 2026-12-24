import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import export_singbox as esb  # noqa: E402
import export_subscription as esub  # noqa: E402


class TestYamlSerialization(unittest.TestCase):
    def test_yaml_escape_reserved_and_special_scalars(self):
        for val in ("NO", "no", "yes", "true", "false", "null", "~", "12345", "007", "", " lead", "-dash", "a:b", "line1\nline2"):
            out = esub.yaml_escape(val)
            self.assertTrue(out.startswith('"') and out.endswith('"'), f"expected quoted for {val!r}, got {out!r}")
            self.assertEqual(json.loads(out), val)

    def test_dump_val_empty_containers_and_types(self):
        doc = {
            "port": 7890,
            "allow-lan": False,
            "empty_map": {},
            "empty_list": [],
            "proxies": [
                {"name": "[NO-dc] 1.2.3.4:443_ss", "password": "true", "udp": True, "extra": None, "opts": {}},
            ],
        }
        dumped = esub.dump_val(doc)
        self.assertIn("port: 7890", dumped)
        self.assertIn("allow-lan: false", dumped)
        self.assertIn("empty_map: {}", dumped)
        self.assertIn("empty_list: []", dumped)
        self.assertIn('password: "true"', dumped)
        self.assertIn("udp: true", dumped)
        self.assertIn("extra: null", dumped)
        self.assertIn("opts: {}", dumped)


class TestUriAndClashExport(unittest.TestCase):
    def test_roundtrip_share_links(self):
        samples = [
            {
                "type": "vless",
                "tag": "vl1",
                "server": "1.2.3.4",
                "server_port": 443,
                "uuid": "11111111-2222-3333-4444-555555555555",
                "tls": {"enabled": True, "server_name": "sni.example.com", "utls": {"enabled": True, "fingerprint": "chrome"}},
                "transport": {"type": "ws", "path": "/ws", "headers": {"Host": "h.example.com"}},
            },
            {
                "type": "shadowsocks",
                "tag": "ss1",
                "server": "5.6.7.8",
                "server_port": 8388,
                "method": "aes-256-gcm",
                "password": "pw:with:colon",
            },
            {
                "type": "trojan",
                "tag": "tj1",
                "server": "tj.example.com",
                "server_port": 443,
                "password": "demo-password",
                "tls": {"enabled": True, "server_name": "tj.example.com"},
            },
            {
                "type": "vmess",
                "tag": "vm1",
                "server": "9.9.9.9",
                "server_port": 8443,
                "uuid": "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                "security": "auto",
                "alter_id": 0,
                "tls": {"enabled": True, "server_name": "vm.example.com"},
                "transport": {"type": "ws", "path": "/v", "headers": {"Host": "vm.example.com"}},
            },
            {
                "type": "hysteria2",
                "tag": "hy1",
                "server": "hy.example.com",
                "server_port": 443,
                "password": "hypw",
                "tls": {"enabled": True, "server_name": "hy.example.com", "insecure": True},
            },
        ]
        for ob in samples:
            uri = esub.to_uri(ob)
            self.assertIsNotNone(uri, f"to_uri failed for {ob['type']}")
            parsed = esb.parse_share_link(uri, ob["tag"])
            self.assertIsNotNone(parsed, f"parse_share_link failed for {uri}")
            self.assertEqual(parsed["type"], ob["type"])
            self.assertEqual(parsed["server"], ob["server"])
            self.assertEqual(parsed["server_port"], ob["server_port"])

    def test_label_outbounds_unique_avoids_collisions(self):
        base = {
            "type": "shadowsocks",
            "tag": "raw1",
            "server": "1.2.3.4",
            "server_port": 443,
            "method": "aes-128-gcm",
            "password": "p1",
            "_meta": {"ip": {"status": "success", "ip": "1.2.3.4", "countryCode": "US", "line_type": "dc"}},
        }
        second = dict(base, tag="raw2", password="p2")
        labeled = esub.label_outbounds_unique([base, second])
        tags = [o["tag"] for o in labeled]
        self.assertEqual(len(tags), 2)
        self.assertEqual(len(set(tags)), 2)
        self.assertEqual(tags[0], "[US-dc] 1.2.3.4:443_shadowsocks")
        self.assertEqual(tags[1], "[US-dc] 1.2.3.4:443_shadowsocks #2")

    def test_clash_legacy_excludes_vless_and_hy2(self):
        vl = {"type": "vless", "tag": "v", "server": "1.1.1.1", "server_port": 443, "uuid": "u"}
        ss = {"type": "shadowsocks", "tag": "s", "server": "1.1.1.1", "server_port": 443, "method": "aes-128-gcm", "password": "p"}
        self.assertIsNotNone(esub.clash_proxy(vl))
        self.assertIsNone(esub.clash_proxy_legacy(vl))
        self.assertIsNotNone(esub.clash_proxy_legacy(ss))

    def test_strip_wireguard_blocks_config_endpoints_reinjection(self):
        test_key = "WG_PRIVATE_KEY_FIXTURE_999"
        with tempfile.TemporaryDirectory(prefix="test-esub-") as td:
            ws = Path(td)
            sb_dir = ws / "nodes" / "sing-box"
            sb_dir.mkdir(parents=True)
            outbounds = [
                {
                    "type": "shadowsocks",
                    "tag": "public_sub_ss_1",
                    "server": "1.2.3.4",
                    "server_port": 8388,
                    "method": "aes-128-gcm",
                    "password": "demo",
                    "_meta": {"ip": {"status": "success", "ip": "1.2.3.4", "countryCode": "US", "line_type": "dc"}},
                },
                {
                    "type": "wireguard",
                    "tag": "wg_in_outbounds",
                    "server": "9.9.9.9",
                    "server_port": 51820,
                    "private_key": test_key,
                    "peer_public_key": "PUBKEY",
                    "local_address": ["10.0.0.2/32"],
                },
            ]
            config = {
                "endpoints": [
                    {
                        "type": "wireguard",
                        "tag": "wg_in_endpoints",
                        "private_key": test_key,
                        "address": ["10.0.0.3/32"],
                        "peers": [{"address": "8.8.8.8", "port": 51820, "public_key": "PUBKEY2"}],
                    }
                ],
                "outbounds": outbounds[:1],
            }
            (sb_dir / "outbounds.json").write_text(json.dumps(outbounds), encoding="utf-8")
            (sb_dir / "config.json").write_text(json.dumps(config), encoding="utf-8")

            proc = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "scripts" / "export_subscription.py"),
                    "--workspace",
                    str(ws),
                    "--no-wireguard-files",
                    "--strip-wireguard-from-singbox",
                    "--no-enrich-ip",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)

            sub_dir = ws / "nodes" / "subscription"
            for artifact in (
                sb_dir / "outbounds.json",
                sub_dir / "fslsb",
                sub_dir / "fslyaml",
                sub_dir / "fslyamlcomp",
                sub_dir / "fsl64",
                sub_dir / "verified_clash.yaml",
            ):
                content = artifact.read_text(encoding="utf-8")
                self.assertNotIn(test_key, content, f"WireGuard private key leaked into {artifact.name}")
                self.assertNotIn("wg_in_endpoints", content, f"WireGuard endpoint reinjected into {artifact.name}")
            self.assertEqual(list((sub_dir / "wireguard").glob("*.conf")) if (sub_dir / "wireguard").exists() else [], [])


if __name__ == "__main__":
    unittest.main()
