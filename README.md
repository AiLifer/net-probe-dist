# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-28 15:09:10](https://img.shields.io/badge/updated-2026--12--28_15%3A09%3A10-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9925.7s](https://img.shields.io/badge/elapsed-9925.7s-lightgrey)
![profiles: 5280](https://img.shields.io/badge/profiles-5280-blue)
![live_hits: 5280](https://img.shields.io/badge/live__hits-5280-brightgreen)
![live_fail: 89676](https://img.shields.io/badge/live__fail-89676-orange)
![kept: 4566](https://img.shields.io/badge/kept-4566-blue)
![new: 714](https://img.shields.io/badge/new-714-success)
![dropped: 344](https://img.shields.io/badge/dropped-344-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-28 15:09:10 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9925.7s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `383888` |
| **Live PASS (pool hits)** | `5280` |
| **Live FAIL** | `89676` |
| **History retained** | `4566` |
| **New PASS** | `714` |
| **History dropped** | `344` |
| **Previous public** | `4910` |
| **Published profiles (deduped)** | `5280` |
| **Share links (exportable)** | `4980` |
| **YAML proxies (exportable)** | `4980` |
| **Protocol mix** | `{"shadowsocks": 2013, "vmess": 1233, "vless": 1665, "hysteria2": 57, "trojan": 12}` |
| **Country mix** | `{"ES": 74, "US": 2343, "NL": 223, "DE": 287, "GB": 434, "CH": 110, "EE": 18, "IL": 14, "FI": 22, "CA": 145, "SK": 8, "FR": 363, "PL": 39, "IE": 32, "AL": 10, "AT": 25, "UA": 12, "RU": 71, "LV": 19, "IT": 95, "JP": 143, "VN": 7, "SE": 81, "RO": 9, "SG": 177, "NZ": 8, "HK": 30, "MY": 8, "AU": 7, "MD": 8, "MX": 21, "PT": 9, "NG": 7, "IS": 8, "BR": 44, "KZ": 9, "TR": 16, "HR": 8, "BE": 77, "AR": 5, "CZ": 6, "KR": 42, "AE": 2, "SA": 4, "LU": 9, "TM": 8, "NO": 14, "GR": 4, "HU": 5, "LT": 18, "RS": 6, "BG": 16, "TH": 2, "IR": 1, "KH": 7, "DK": 5, "EG": 7, "TW": 10, "CN": 3, "ZA": 11, "LK": 8, "NP": 6, "IN": 13, "TJ": 8, "PH": 6, "CO": 6, "ID": 8, "ME": 4, "BH": 1, "NE": 2, "BZ": 1, "AM": 1, "PE": 7, "OM": 1, "BY": 1, "BA": 1}` |
| **Line type mix** | `{"proxy": 2934, "home": 408, "dc": 1362, "mobile": 576}` |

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
| `fsl64` | encoded blob | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fsl64 |
| `fslyaml` | YAML pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslyaml |
| `fslsb` | JSON runtime pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslsb |
| `fslyamlcomp` | legacy YAML pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslyamlcomp |
| manifest | build metadata | https://github.com/AiLifer/net-probe-dist/releases/latest/download/manifest.json |

Release page: https://github.com/AiLifer/net-probe-dist/releases/latest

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
