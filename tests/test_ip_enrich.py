import socket
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import ip_enrich  # noqa: E402


class TestIpEnrich(unittest.TestCase):
    def test_classify_type(self):
        self.assertEqual(ip_enrich.classify_type({"status": "fail"}), "unknown")
        self.assertEqual(ip_enrich.classify_type({"status": "success", "proxy": True}), "proxy")
        self.assertEqual(ip_enrich.classify_type({"status": "success", "mobile": True}), "mobile")
        self.assertEqual(ip_enrich.classify_type({"status": "success", "hosting": True}), "dc")
        self.assertEqual(ip_enrich.classify_type({"status": "success", "isp": "Cloudflare Inc"}), "dc")
        self.assertEqual(
            ip_enrich.classify_type({"status": "success", "hosting": False, "mobile": False, "isp": "Comcast Cable"}),
            "home",
        )

    def test_resolve_host_does_not_mutate_global_socket_timeout(self):
        before = socket.getdefaulttimeout()
        try:
            socket.setdefaulttimeout(12.5)
            self.assertEqual(ip_enrich.resolve_host("1.2.3.4", timeout=1.0), "1.2.3.4")
            self.assertEqual(socket.getdefaulttimeout(), 12.5)
            ip_enrich.resolve_host("localhost", timeout=1.0)
            self.assertEqual(socket.getdefaulttimeout(), 12.5)
        finally:
            socket.setdefaulttimeout(before)

    def test_dedupe_by_endpoint_modes(self):
        obs = [
            {
                "type": "vless",
                "tag": "n1",
                "server": "a.example.com",
                "server_port": 443,
                "uuid": "u1",
                "transport": {"type": "ws", "path": "/a"},
                "_meta": {"ip": {"status": "success", "ip": "1.2.3.4"}},
            },
            {
                "type": "vless",
                "tag": "n2",
                "server": "1.2.3.4",
                "server_port": 443,
                "uuid": "u2",
                "tls": {"enabled": True, "server_name": "sni.test"},
                "transport": {"type": "ws", "path": "/b"},
                "_meta": {"ip": {"status": "success", "ip": "1.2.3.4"}},
            },
        ]
        deduped_ip, stats_ip = ip_enrich.dedupe_by_endpoint(obs, mode="ip-port")
        self.assertEqual(len(deduped_ip), 1)
        self.assertEqual(deduped_ip[0]["tag"], "n2")
        self.assertEqual(stats_ip["removed"], 1)

        deduped_path, _ = ip_enrich.dedupe_by_endpoint(obs, mode="ip-port-path")
        self.assertEqual(len(deduped_path), 2)

    def test_lookup_batch_falls_back_when_primary_misses_ip(self):
        def fake_http_json(url, data=None, timeout=30):
            if "batch" in url:
                return [{"status": "success", "query": "1.1.1.1", "countryCode": "US", "hosting": True}]
            return {
                "success": True,
                "country": "Germany",
                "country_code": "DE",
                "region": "Hesse",
                "city": "Frankfurt",
                "connection": {"asn": 24940, "org": "Hetzner Online GmbH", "isp": "Hetzner"},
            }

        with mock.patch.object(ip_enrich, "http_json", side_effect=fake_http_json):
            res = ip_enrich.lookup_batch(["1.1.1.1", "2.2.2.2"], pauses=0.0)
        self.assertEqual(res["1.1.1.1"]["countryCode"], "US")
        self.assertEqual(res["2.2.2.2"]["countryCode"], "DE")
        self.assertEqual(ip_enrich.classify_type(res["2.2.2.2"]), "dc")

    def test_enrich_outbounds_uses_cache(self):
        obs = [{"type": "shadowsocks", "tag": "s1", "server": "1.1.1.1", "server_port": 443}]
        cache = {
            "ips": {
                "1.1.1.1": {
                    "status": "success",
                    "query": "1.1.1.1",
                    "country": "United States",
                    "countryCode": "US",
                    "hosting": True,
                    "line_type": "dc",
                    "line_type_label": "datacenter",
                    "line_type_zh": "机房",
                }
            }
        }
        with mock.patch.object(ip_enrich, "lookup_batch", return_value={}) as mocked_lookup:
            obs2, result = ip_enrich.enrich_outbounds(obs, cache, resolve_workers=4, force=False)
        mocked_lookup.assert_called_once_with([])
        self.assertEqual(obs2[0]["_meta"]["ip"]["countryCode"], "US")
        self.assertEqual(result["stats"]["by_country"]["US"], 1)


if __name__ == "__main__":
    unittest.main()
