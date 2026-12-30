# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-30 09:51:55](https://img.shields.io/badge/updated-2026--12--30_09%3A51%3A55-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9690.0s](https://img.shields.io/badge/elapsed-9690.0s-lightgrey)
![profiles: 5693](https://img.shields.io/badge/profiles-5693-blue)
![live_hits: 5693](https://img.shields.io/badge/live__hits-5693-brightgreen)
![live_fail: 93972](https://img.shields.io/badge/live__fail-93972-orange)
![kept: 4842](https://img.shields.io/badge/kept-4842-blue)
![new: 851](https://img.shields.io/badge/new-851-success)
![dropped: 165](https://img.shields.io/badge/dropped-165-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-30 09:51:55 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9690.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `434749` |
| **Live PASS (pool hits)** | `5693` |
| **Live FAIL** | `93972` |
| **History retained** | `4842` |
| **New PASS** | `851` |
| **History dropped** | `165` |
| **Previous public** | `5007` |
| **Published profiles (deduped)** | `5693` |
| **Share links (exportable)** | `5525` |
| **YAML proxies (exportable)** | `5525` |
| **Protocol mix** | `{"shadowsocks": 2029, "vmess": 1363, "hysteria2": 45, "vless": 2077, "trojan": 11}` |
| **Country mix** | `{"ES": 77, "CH": 124, "US": 2539, "FR": 410, "GB": 464, "DE": 323, "NL": 261, "FI": 20, "PL": 38, "JP": 133, "BG": 20, "EE": 19, "IE": 35, "ME": 4, "AL": 11, "AT": 29, "CA": 161, "RU": 33, "ZA": 15, "VN": 7, "KZ": 11, "SE": 91, "RO": 11, "SG": 154, "HK": 41, "CZ": 9, "MD": 10, "IS": 10, "IT": 111, "SK": 11, "IL": 12, "LK": 8, "BE": 84, "LU": 11, "TR": 16, "PT": 9, "EG": 6, "KR": 45, "BR": 49, "TW": 11, "SA": 4, "NG": 7, "LV": 26, "MX": 23, "UA": 14, "TM": 8, "NO": 14, "GR": 5, "HU": 5, "LT": 19, "RS": 7, "AR": 6, "TH": 2, "BY": 1, "MY": 9, "DK": 6, "TJ": 8, "CN": 3, "AU": 6, "ID": 9, "NP": 6, "NZ": 8, "IN": 13, "KH": 7, "PH": 7, "CO": 7, "HR": 8, "PE": 7, "BH": 2, "AE": 2, "OM": 1, "NE": 1, "BA": 1, "IR": 1, "BZ": 1, "CR": 1, "MT": 1, "AM": 2, "CY": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 3081, "home": 414, "mobile": 637, "dc": 1561}` |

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
