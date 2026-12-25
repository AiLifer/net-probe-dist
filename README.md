# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-25 15:14:35](https://img.shields.io/badge/updated-2026--12--25_15%3A14%3A35-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10159.6s](https://img.shields.io/badge/elapsed-10159.6s-lightgrey)
![profiles: 4531](https://img.shields.io/badge/profiles-4531-blue)
![live_hits: 4531](https://img.shields.io/badge/live__hits-4531-brightgreen)
![live_fail: 94143](https://img.shields.io/badge/live__fail-94143-orange)
![kept: 4031](https://img.shields.io/badge/kept-4031-blue)
![new: 500](https://img.shields.io/badge/new-500-success)
![dropped: 491](https://img.shields.io/badge/dropped-491-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-25 15:14:35 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10159.6s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `415146` |
| **Live PASS (pool hits)** | `4531` |
| **Live FAIL** | `94143` |
| **History retained** | `4031` |
| **New PASS** | `500` |
| **History dropped** | `491` |
| **Previous public** | `4522` |
| **Published profiles (deduped)** | `4531` |
| **Share links (exportable)** | `4332` |
| **YAML proxies (exportable)** | `4332` |
| **Protocol mix** | `{"shadowsocks": 1742, "vmess": 1017, "vless": 1522, "hysteria2": 42, "trojan": 9}` |
| **Country mix** | `{"DE": 261, "CH": 87, "US": 2034, "FR": 299, "NL": 205, "BG": 17, "IE": 43, "ES": 71, "RO": 8, "FI": 24, "PL": 37, "AU": 6, "GB": 331, "RU": 25, "HK": 35, "AL": 9, "AT": 18, "SE": 87, "KR": 30, "IT": 98, "JP": 145, "VN": 6, "SG": 117, "NZ": 7, "BR": 16, "MY": 5, "MD": 10, "EE": 28, "CA": 126, "MX": 11, "PT": 6, "IL": 11, "LU": 7, "IS": 9, "TR": 12, "HR": 6, "AR": 5, "ZZ": 12, "AE": 2, "SK": 11, "TM": 8, "BE": 66, "NO": 12, "HU": 4, "LV": 7, "LT": 21, "RS": 5, "CZ": 5, "IN": 10, "GR": 3, "KZ": 4, "UA": 12, "ZA": 11, "KH": 5, "DK": 5, "EG": 7, "TJ": 7, "CN": 2, "TW": 9, "NP": 6, "PH": 5, "NG": 4, "CO": 6, "PE": 7, "ID": 5, "LK": 7, "NE": 3, "TH": 2, "CR": 2, "ME": 1, "AM": 1, "SA": 2}` |
| **Line type mix** | `{"dc": 1200, "proxy": 2550, "mobile": 461, "home": 308, "unknown": 12}` |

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
