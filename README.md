# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-17 11:13:29](https://img.shields.io/badge/updated-2026--12--17_11%3A13%3A29-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11800.0s](https://img.shields.io/badge/elapsed-11800.0s-lightgrey)
![profiles: 2341](https://img.shields.io/badge/profiles-2341-blue)
![live_hits: 2341](https://img.shields.io/badge/live__hits-2341-brightgreen)
![live_fail: 90330](https://img.shields.io/badge/live__fail-90330-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 2341](https://img.shields.io/badge/new-2341-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-17 11:13:29 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11800.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `408563` |
| **Live PASS (pool hits)** | `2341` |
| **Live FAIL** | `90330` |
| **History retained** | `0` |
| **New PASS** | `2341` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `2341` |
| **Share links (exportable)** | `1939` |
| **YAML proxies (exportable)** | `1939` |
| **Protocol mix** | `{"shadowsocks": 503, "vmess": 265, "vless": 1080, "hysteria2": 70, "trojan": 21}` |
| **Country mix** | `{"US": 829, "DE": 102, "NL": 138, "MD": 5, "GB": 58, "ES": 21, "FI": 15, "CH": 18, "FR": 60, "SG": 77, "EE": 9, "CA": 91, "TR": 10, "IE": 20, "ZA": 5, "AL": 2, "AT": 9, "HK": 40, "KR": 17, "PL": 41, "BG": 12, "MY": 4, "LT": 14, "JP": 129, "IN": 7, "VN": 3, "SE": 25, "CZ": 2, "AU": 9, "UA": 4, "IT": 32, "IS": 1, "IL": 14, "EG": 2, "AR": 3, "LU": 3, "KZ": 3, "LV": 14, "GR": 2, "TJ": 2, "RU": 14, "IR": 3, "NE": 3, "TM": 1, "BE": 9, "TW": 5, "BR": 7, "ID": 6, "LK": 1, "HU": 1, "AE": 8, "TH": 2, "HR": 3, "SK": 5, "NO": 2, "RO": 2, "BA": 1, "PT": 2, "CN": 3, "PH": 1, "MT": 1, "MX": 2, "CY": 2, "AM": 2, "SA": 1, "RS": 1, "BZ": 2, "CR": 3, "DK": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 869, "dc": 926, "mobile": 31, "home": 121}` |

### Number funnel

These fields are **not** the same quantity:

1. **Candidates (unique)** — 本轮公开订阅去重候选  
2. **Pool** — 候选 ∪ 历史 public（累积）；历史节点**每轮复测**  
3. **Live PASS / FAIL** — 对本轮 pool 的测活结果  
4. **History retained / New PASS / History dropped** — 累积账本：留下的老节点 / 新通过 / 被淘汰的老节点  
5. **Published profiles** — 指纹去重后的最终 outbound（`fslsb` / `outbounds.json`）  
6. **Share links / YAML** — 可导出分享链的节点（vless/ss/trojan/vmess/hysteria2）

Mode: **accumulate**（默认）= 累积 + 历史复测；`--fresh` = 仅本轮、不累积。

## Latest packages

| Code | Package | Latest link |
| --- | --- | --- |
| `fsl64` | encoded blob | https://github.com/lazzman/net-probe-dist/releases/latest/download/fsl64 |
| `fslyaml` | YAML pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslyaml |
| `fslsb` | JSON runtime pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslsb |
| `fslyamlcomp` | legacy YAML pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslyamlcomp |
| manifest | build metadata | https://github.com/lazzman/net-probe-dist/releases/latest/download/manifest.json |

Release page: https://github.com/lazzman/net-probe-dist/releases/latest

Swap the filename (`fsl64` → other code) to switch format.

### Split packages (geo / line type)

IP enrichment classifies each live node, then emits extra packs:

| Kind | Example asset | Meaning |
| --- | --- | --- |
| all | `fsl64` | everything |
| by country | `geo-US-fsl64` | countryCode=US |
| by type | `type-dc-fsl64` | datacenter/机房 |
| by type | `type-home-fsl64` | residential/家宽 |
| by type | `type-mobile-fsl64` | mobile |
| by type | `type-proxy-fsl64` | proxy |
| index | `splits.json` / `SPLITS.md` | full list + counts |

Same swap rule: `geo-US-fsl64` → `geo-US-fslyaml` / `geo-US-fslsb`.


## Automation

- Workflow: `publish-dist` (every 6 hours + manual)
- Uploads/clobbers assets on release tag `dist`
- Each run refreshes **Last update** + **Workers** badges/table on this README
- Git tree keeps code + status pointers only (no large blobs)

## Local

```bash
python3 scripts/ci_public_sub_pipeline.py --workspace . --workers 24
python3 scripts/render_readme.py --workspace .
# outputs under ./dist ; publish with:
#   gh release upload dist dist/fsl64 dist/fslyaml dist/fslsb dist/fslyamlcomp dist/manifest.json --clobber
```

## Safety

- No WireGuard private key files in releases
- Lab/CI artifacts only; may go stale
