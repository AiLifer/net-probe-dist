import base64
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import timeutil  # noqa: E402


def _load_public_sub_fetch():
    p = ROOT / "analysis" / "findings" / "public_sub_fetch.py"
    spec = importlib.util.spec_from_file_location("public_sub_fetch", p)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


class TestPublicSubFetch(unittest.TestCase):
    def test_load_default_and_custom_sources(self):
        mod = _load_public_sub_fetch()
        self.assertGreater(len(mod.SOURCES), 20)
        with tempfile.TemporaryDirectory() as td:
            cfg = Path(td) / "sources.json"
            cfg.write_text(
                json.dumps({"sources": ["https://a.test/1", "# comment", "", "https://a.test/1", "https://b.test/2"]}),
                encoding="utf-8",
            )
            self.assertEqual(mod.load_sources(cfg), ["https://a.test/1", "https://b.test/2"])

    def test_extract_links_plain_and_base64(self):
        mod = _load_public_sub_fetch()
        plain = "vless://uuid@1.1.1.1:443#a\ntrojan://pw@2.2.2.2:443#b\n"
        self.assertEqual(len(mod.extract_links(plain)), 2)

        encoded = base64.b64encode(plain.encode()).decode()
        self.assertEqual(len(mod.extract_links(encoded)), 2)

    def test_collect_dedup_and_attribution(self):
        mod = _load_public_sub_fetch()
        responses = {
            "https://src1.test/sub": (200, "vless://u1@1.1.1.1:443#a\nvless://u2@2.2.2.2:443#b\n"),
            "https://src2.test/sub": (200, "vless://u2@2.2.2.2:443#b\ntrojan://pw@3.3.3.3:443#c\n"),
        }
        with mock.patch.object(mod, "fetch", side_effect=lambda u, timeout=20.0: responses[u]):
            data = mod.collect(full=True, sources=list(responses.keys()))
        self.assertEqual(data["total_unique"], 3)
        by_url = {m["url"]: m for m in data["sources"]}
        self.assertEqual(by_url["https://src1.test/sub"]["unique_first_touch"], 2)
        self.assertEqual(by_url["https://src2.test/sub"]["unique_first_touch"], 1)
        self.assertEqual(by_url["https://src2.test/sub"]["overlap_only"], 1)


class TestTimeutilAndRenderReadme(unittest.TestCase):
    def test_timeutil_converts_utc_to_shanghai(self):
        self.assertEqual(timeutil.to_shanghai_iso("2026-08-04T00:00:00Z"), "2026-08-04T08:00:00+08:00")
        self.assertEqual(timeutil.to_shanghai_display("2026-08-04T00:00:00Z"), "2026-08-04 08:00:00 CST")
        self.assertEqual(timeutil.to_shanghai_badge("2026-08-04T00:00:00Z"), "2026-08-04 08:00:00")

    def test_render_readme_outputs_both_files(self):
        with tempfile.TemporaryDirectory() as td:
            ws = Path(td)
            (ws / "STATUS.json").write_text(
                json.dumps(
                    {
                        "updated_at": "2026-12-24T12:00:00+08:00",
                        "conclusion": "success",
                        "subscription": {
                            "share_link_count": 10,
                            "clash_proxy_count": 10,
                            "by_protocol": {"vless": 10},
                            "by_country": {"US": 10},
                            "by_line_type": {"dc": 10},
                        },
                        "singbox": {
                            "verified": 10,
                            "public_unique": 100,
                            "public_new_pass": 10,
                            "public_fail": 90,
                            "retained_history_pass": 4,
                            "new_pass": 6,
                            "history_dropped": 2,
                            "previous_public": 6,
                        },
                        "worker": {"workers": 24, "elapsed_sec": 120.5, "conclusion": "success"},
                    }
                ),
                encoding="utf-8",
            )
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "render_readme.py"), "--workspace", str(ws)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            readme = (ws / "README.md").read_text(encoding="utf-8")
            dist_readme = (ws / "dist" / "README.md").read_text(encoding="utf-8")
            self.assertIn("2026-12-24 12:00:00 CST", readme)
            self.assertIn("120.5s", readme)
            self.assertIn("2026-12-24 12:00:00 CST", dist_readme)


if __name__ == "__main__":
    unittest.main()
