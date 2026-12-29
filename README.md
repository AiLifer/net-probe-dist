# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-29 12:23:39](https://img.shields.io/badge/updated-2026--12--29_12%3A23%3A39-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10002.4s](https://img.shields.io/badge/elapsed-10002.4s-lightgrey)
![profiles: 5896](https://img.shields.io/badge/profiles-5896-blue)
![live_hits: 5896](https://img.shields.io/badge/live__hits-5896-brightgreen)
![live_fail: 94158](https://img.shields.io/badge/live__fail-94158-orange)
![kept: 4838](https://img.shields.io/badge/kept-4838-blue)
![new: 1058](https://img.shields.io/badge/new-1058-success)
![dropped: 165](https://img.shields.io/badge/dropped-165-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-29 12:23:39 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10002.4s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `426582` |
| **Live PASS (pool hits)** | `5896` |
| **Live FAIL** | `94158` |
| **History retained** | `4838` |
| **New PASS** | `1058` |
| **History dropped** | `165` |
| **Previous public** | `5003` |
| **Published profiles (deduped)** | `5896` |
| **Share links (exportable)** | `5597` |
| **YAML proxies (exportable)** | `5597` |
| **Protocol mix** | `{"shadowsocks": 2050, "vmess": 1345, "hysteria2": 62, "trojan": 20, "vless": 2120}` |
| **Country mix** | `{"ES": 94, "US": 2649, "FR": 410, "NL": 249, "CH": 121, "FI": 21, "DE": 337, "IL": 12, "GB": 473, "SG": 186, "IE": 33, "AL": 11, "AT": 24, "UA": 14, "RU": 42, "ZA": 14, "IT": 108, "PL": 27, "LV": 23, "JP": 175, "CA": 174, "VN": 7, "SE": 92, "RO": 10, "HK": 54, "CZ": 8, "MD": 10, "EE": 13, "IS": 8, "PT": 11, "LK": 8, "KZ": 8, "BR": 48, "TR": 14, "HR": 8, "BE": 83, "AR": 6, "KR": 43, "ID": 8, "AE": 2, "SA": 4, "NG": 9, "LU": 9, "SK": 11, "TM": 8, "NO": 14, "GR": 5, "HU": 5, "LT": 19, "RS": 7, "BG": 18, "IN": 13, "TH": 3, "MY": 10, "KH": 7, "DK": 6, "PH": 7, "MX": 23, "TJ": 8, "CN": 3, "AU": 8, "TW": 12, "NP": 6, "NZ": 7, "CO": 6, "PE": 7, "ME": 4, "BH": 1, "EG": 6, "OM": 1, "NE": 1, "BY": 2, "IR": 1, "CR": 3, "MT": 1, "CY": 1, "AM": 2}` |
| **Line type mix** | `{"proxy": 3138, "mobile": 632, "home": 466, "dc": 1660}` |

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
