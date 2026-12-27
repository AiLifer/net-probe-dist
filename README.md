# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-27 08:12:48](https://img.shields.io/badge/updated-2026--12--27_08%3A12%3A48-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9915.8s](https://img.shields.io/badge/elapsed-9915.8s-lightgrey)
![profiles: 4896](https://img.shields.io/badge/profiles-4896-blue)
![live_hits: 4899](https://img.shields.io/badge/live__hits-4899-brightgreen)
![live_fail: 90645](https://img.shields.io/badge/live__fail-90645-orange)
![kept: 4169](https://img.shields.io/badge/kept-4169-blue)
![new: 730](https://img.shields.io/badge/new-730-success)
![dropped: 223](https://img.shields.io/badge/dropped-223-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-27 08:12:48 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9915.8s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `399509` |
| **Live PASS (pool hits)** | `4899` |
| **Live FAIL** | `90645` |
| **History retained** | `4169` |
| **New PASS** | `730` |
| **History dropped** | `223` |
| **Previous public** | `4392` |
| **Published profiles (deduped)** | `4896` |
| **Share links (exportable)** | `4767` |
| **YAML proxies (exportable)** | `4767` |
| **Protocol mix** | `{"shadowsocks": 1984, "vmess": 1194, "vless": 1521, "hysteria2": 57, "trojan": 11}` |
| **Country mix** | `{"CH": 108, "NL": 211, "US": 2139, "GB": 405, "IE": 47, "DE": 269, "PL": 29, "ES": 67, "FI": 15, "FR": 359, "ZA": 11, "AL": 10, "AT": 25, "UA": 8, "RU": 29, "KR": 37, "IT": 93, "JP": 97, "CA": 135, "VN": 7, "SE": 77, "RO": 9, "SG": 131, "HK": 114, "CZ": 5, "MD": 8, "EE": 16, "IS": 8, "PT": 9, "IL": 15, "LK": 7, "BR": 36, "LU": 6, "TR": 10, "HR": 8, "AR": 6, "AE": 3, "SK": 11, "TM": 8, "BE": 76, "NO": 15, "GR": 4, "HU": 5, "ID": 8, "LT": 17, "RS": 6, "BG": 20, "LV": 19, "SA": 3, "KZ": 4, "AU": 8, "KH": 7, "DK": 5, "MX": 19, "CN": 3, "TJ": 7, "TW": 10, "NP": 6, "NZ": 8, "MY": 7, "PH": 7, "NG": 6, "PE": 7, "ME": 4, "BH": 1, "TH": 2, "IN": 10, "CO": 6, "EG": 6, "BA": 1, "IR": 1}` |
| **Line type mix** | `{"proxy": 2793, "mobile": 542, "home": 339, "dc": 1222}` |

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
