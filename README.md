# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-28 08:38:12](https://img.shields.io/badge/updated-2026--12--28_08%3A38%3A12-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9832.6s](https://img.shields.io/badge/elapsed-9832.6s-lightgrey)
![profiles: 5055](https://img.shields.io/badge/profiles-5055-blue)
![live_hits: 5055](https://img.shields.io/badge/live__hits-5055-brightgreen)
![live_fail: 88750](https://img.shields.io/badge/live__fail-88750-orange)
![kept: 4264](https://img.shields.io/badge/kept-4264-blue)
![new: 791](https://img.shields.io/badge/new-791-success)
![dropped: 248](https://img.shields.io/badge/dropped-248-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-28 08:38:12 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9832.6s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `372369` |
| **Live PASS (pool hits)** | `5055` |
| **Live FAIL** | `88750` |
| **History retained** | `4264` |
| **New PASS** | `791` |
| **History dropped** | `248` |
| **Previous public** | `4512` |
| **Published profiles (deduped)** | `5055` |
| **Share links (exportable)** | `4910` |
| **YAML proxies (exportable)** | `4910` |
| **Protocol mix** | `{"shadowsocks": 2004, "vmess": 1123, "hysteria2": 60, "vless": 1710, "trojan": 13}` |
| **Country mix** | `{"CH": 112, "NL": 237, "US": 2274, "GB": 412, "PL": 29, "DE": 271, "ES": 80, "FI": 17, "HK": 43, "SG": 156, "FR": 359, "IE": 40, "ZA": 11, "AL": 10, "AT": 26, "UA": 9, "RU": 30, "LV": 19, "KR": 38, "IT": 90, "JP": 109, "BR": 40, "RO": 10, "NZ": 7, "SE": 75, "CZ": 9, "AU": 9, "MD": 10, "EE": 23, "IS": 9, "CA": 125, "PT": 9, "TM": 8, "NG": 6, "LK": 8, "KZ": 4, "LU": 8, "TR": 15, "TJ": 8, "EG": 7, "LT": 18, "AR": 5, "NE": 2, "AE": 4, "SA": 4, "SK": 11, "BE": 70, "NO": 14, "GR": 4, "HU": 5, "RS": 6, "BG": 15, "TH": 2, "VN": 7, "MY": 9, "HR": 7, "KH": 7, "DK": 5, "PH": 6, "CN": 3, "TW": 10, "NP": 6, "MX": 16, "IN": 12, "IL": 14, "CO": 6, "PE": 7, "ID": 9, "ME": 4, "BH": 1, "OM": 1, "BY": 1, "BA": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 2844, "mobile": 575, "home": 372, "dc": 1264}` |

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
