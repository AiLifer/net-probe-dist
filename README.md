# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-26 15:05:50](https://img.shields.io/badge/updated-2026--12--26_15%3A05%3A50-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10043.9s](https://img.shields.io/badge/elapsed-10043.9s-lightgrey)
![profiles: 4750](https://img.shields.io/badge/profiles-4750-blue)
![live_hits: 4751](https://img.shields.io/badge/live__hits-4751-brightgreen)
![live_fail: 93332](https://img.shields.io/badge/live__fail-93332-orange)
![kept: 4177](https://img.shields.io/badge/kept-4177-blue)
![new: 574](https://img.shields.io/badge/new-574-success)
![dropped: 618](https://img.shields.io/badge/dropped-618-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-26 15:05:50 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10043.9s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `405398` |
| **Live PASS (pool hits)** | `4751` |
| **Live FAIL** | `93332` |
| **History retained** | `4177` |
| **New PASS** | `574` |
| **History dropped** | `618` |
| **Previous public** | `4795` |
| **Published profiles (deduped)** | `4750` |
| **Share links (exportable)** | `4493` |
| **YAML proxies (exportable)** | `4493` |
| **Protocol mix** | `{"shadowsocks": 1779, "vmess": 1069, "vless": 1565, "hysteria2": 69, "trojan": 11}` |
| **Country mix** | `{"FR": 302, "ES": 73, "US": 2168, "GB": 358, "DE": 275, "CH": 92, "NL": 204, "FI": 20, "IE": 42, "RO": 8, "BG": 17, "JP": 161, "PL": 26, "RU": 42, "AL": 10, "AT": 21, "UA": 11, "ZA": 11, "CA": 136, "VN": 6, "SE": 73, "SG": 144, "NZ": 7, "MX": 15, "HK": 34, "MY": 5, "AU": 7, "MD": 8, "EE": 18, "IS": 9, "IT": 83, "PT": 7, "IL": 14, "BR": 25, "LU": 6, "TR": 12, "HR": 6, "AR": 4, "AE": 2, "SK": 11, "TM": 8, "BE": 66, "NO": 13, "HU": 3, "LT": 25, "RS": 7, "CZ": 5, "GR": 3, "KR": 29, "KH": 6, "TW": 10, "DK": 5, "TJ": 7, "EG": 6, "LV": 6, "NP": 6, "IN": 11, "PH": 6, "NG": 4, "PE": 7, "LK": 7, "ME": 4, "KZ": 6, "NE": 2, "AM": 1, "TH": 3, "CO": 5, "ID": 8, "CR": 2, "CN": 4, "SA": 2}` |
| **Line type mix** | `{"proxy": 2634, "mobile": 497, "dc": 1278, "home": 341}` |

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
