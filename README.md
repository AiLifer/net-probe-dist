# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-30 15:27:38](https://img.shields.io/badge/updated-2026--12--30_15%3A27%3A38-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9682.2s](https://img.shields.io/badge/elapsed-9682.2s-lightgrey)
![profiles: 5365](https://img.shields.io/badge/profiles-5365-blue)
![live_hits: 5365](https://img.shields.io/badge/live__hits-5365-brightgreen)
![live_fail: 94511](https://img.shields.io/badge/live__fail-94511-orange)
![kept: 4883](https://img.shields.io/badge/kept-4883-blue)
![new: 482](https://img.shields.io/badge/new-482-success)
![dropped: 642](https://img.shields.io/badge/dropped-642-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-30 15:27:38 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9682.2s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `432665` |
| **Live PASS (pool hits)** | `5365` |
| **Live FAIL** | `94511` |
| **History retained** | `4883` |
| **New PASS** | `482` |
| **History dropped** | `642` |
| **Previous public** | `5525` |
| **Published profiles (deduped)** | `5365` |
| **Share links (exportable)** | `5111` |
| **YAML proxies (exportable)** | `5111` |
| **Protocol mix** | `{"shadowsocks": 2012, "vmess": 1363, "vless": 1678, "hysteria2": 44, "trojan": 14}` |
| **Country mix** | `{"ES": 75, "FR": 400, "US": 2219, "FI": 21, "NL": 243, "DE": 355, "BG": 18, "PL": 35, "CH": 125, "GB": 477, "JP": 147, "SG": 176, "IE": 34, "ME": 4, "AL": 11, "AT": 24, "RU": 40, "ZA": 14, "LV": 21, "VN": 7, "KZ": 9, "SE": 98, "RO": 9, "NZ": 8, "HK": 36, "CZ": 5, "MY": 8, "MD": 8, "EE": 15, "IS": 9, "CA": 131, "IT": 119, "SK": 11, "NG": 8, "IL": 12, "BE": 84, "EG": 7, "LU": 11, "BR": 48, "TR": 14, "PT": 9, "KR": 45, "TW": 10, "AE": 3, "SA": 4, "KH": 7, "UA": 11, "TM": 8, "NO": 15, "GR": 6, "HU": 5, "LT": 18, "RS": 7, "AR": 6, "TH": 2, "BY": 1, "CO": 7, "DK": 5, "TJ": 8, "IN": 11, "AU": 5, "MX": 22, "ID": 8, "NP": 6, "PH": 8, "HR": 7, "PE": 7, "LK": 8, "BH": 1, "OM": 1, "CR": 2, "NE": 1, "BA": 1, "IR": 1, "AM": 1, "CN": 1, "CL": 1}` |
| **Line type mix** | `{"proxy": 3087, "mobile": 631, "home": 441, "dc": 1206}` |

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
