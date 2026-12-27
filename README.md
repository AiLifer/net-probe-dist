# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-27 23:00:46](https://img.shields.io/badge/updated-2026--12--27_23%3A00%3A46-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 8805.5s](https://img.shields.io/badge/elapsed-8805.5s-lightgrey)
![profiles: 4589](https://img.shields.io/badge/profiles-4589-blue)
![live_hits: 4589](https://img.shields.io/badge/live__hits-4589-brightgreen)
![live_fail: 72984](https://img.shields.io/badge/live__fail-72984-orange)
![kept: 4258](https://img.shields.io/badge/kept-4258-blue)
![new: 331](https://img.shields.io/badge/new-331-success)
![dropped: 611](https://img.shields.io/badge/dropped-611-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-27 23:00:46 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `8805.5s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `240166` |
| **Live PASS (pool hits)** | `4589` |
| **Live FAIL** | `72984` |
| **History retained** | `4258` |
| **New PASS** | `331` |
| **History dropped** | `611` |
| **Previous public** | `4869` |
| **Published profiles (deduped)** | `4589` |
| **Share links (exportable)** | `4512` |
| **YAML proxies (exportable)** | `4512` |
| **Protocol mix** | `{"shadowsocks": 2004, "vless": 1426, "hysteria2": 61, "vmess": 1012, "trojan": 9}` |
| **Country mix** | `{"NL": 204, "CH": 104, "US": 2093, "GB": 393, "PL": 27, "ES": 61, "DE": 214, "FI": 14, "FR": 362, "IE": 36, "ZA": 11, "AL": 10, "AT": 23, "UA": 9, "RU": 24, "KR": 35, "IT": 81, "JP": 89, "CA": 103, "BR": 38, "VN": 6, "SE": 69, "RO": 9, "SG": 138, "HK": 28, "CZ": 6, "MY": 7, "EE": 17, "IS": 9, "PT": 9, "TM": 8, "IL": 14, "LK": 6, "MD": 8, "LU": 8, "TR": 12, "TJ": 8, "EG": 6, "LT": 17, "AR": 4, "ZZ": 1, "ID": 7, "IN": 10, "KZ": 4, "AE": 3, "NG": 6, "LV": 19, "SK": 12, "BE": 70, "BG": 18, "NO": 13, "GR": 3, "HU": 5, "RS": 6, "AU": 7, "HR": 7, "KH": 7, "DK": 4, "IR": 2, "TW": 10, "MX": 11, "NP": 4, "NZ": 7, "PH": 5, "PE": 7, "ME": 4, "BH": 1, "SA": 4, "CO": 6, "OM": 1, "TH": 2, "NE": 1, "BY": 1, "BA": 1}` |
| **Line type mix** | `{"proxy": 2648, "mobile": 560, "dc": 1073, "home": 307, "unknown": 1}` |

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
