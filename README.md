# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-29 02:29:33](https://img.shields.io/badge/updated-2026--12--29_02%3A29%3A33-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10585.1s](https://img.shields.io/badge/elapsed-10585.1s-lightgrey)
![profiles: 5110](https://img.shields.io/badge/profiles-5110-blue)
![live_hits: 5111](https://img.shields.io/badge/live__hits-5111-brightgreen)
![live_fail: 94441](https://img.shields.io/badge/live__fail-94441-orange)
![kept: 4531](https://img.shields.io/badge/kept-4531-blue)
![new: 580](https://img.shields.io/badge/new-580-success)
![dropped: 449](https://img.shields.io/badge/dropped-449-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-29 02:29:33 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10585.1s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `421624` |
| **Live PASS (pool hits)** | `5111` |
| **Live FAIL** | `94441` |
| **History retained** | `4531` |
| **New PASS** | `580` |
| **History dropped** | `449` |
| **Previous public** | `4980` |
| **Published profiles (deduped)** | `5110` |
| **Share links (exportable)** | `5003` |
| **YAML proxies (exportable)** | `5003` |
| **Protocol mix** | `{"shadowsocks": 1994, "vmess": 1355, "hysteria2": 52, "vless": 1594, "trojan": 8}` |
| **Country mix** | `{"ES": 83, "US": 2209, "CH": 118, "GB": 462, "NL": 237, "PL": 33, "FI": 15, "IL": 15, "FR": 412, "DE": 303, "IE": 30, "AL": 11, "AT": 22, "ZA": 12, "IT": 104, "LV": 18, "JP": 76, "CA": 129, "VN": 7, "SE": 86, "RO": 10, "SG": 148, "HK": 36, "CZ": 7, "MD": 8, "EE": 16, "IS": 9, "PT": 9, "LK": 8, "RU": 27, "KZ": 6, "BR": 44, "TR": 6, "HR": 8, "BE": 80, "AR": 6, "KR": 42, "ID": 8, "SA": 3, "NG": 8, "LU": 9, "SK": 13, "UA": 8, "TM": 8, "NO": 14, "GR": 5, "HU": 5, "LT": 17, "RS": 7, "BG": 15, "IN": 13, "TH": 4, "MY": 8, "KH": 7, "DK": 5, "PH": 7, "MX": 22, "TJ": 8, "CN": 3, "AU": 7, "TW": 8, "NP": 6, "NZ": 8, "CO": 5, "PE": 7, "ME": 4, "BH": 1, "NE": 2, "AE": 1, "EG": 7, "OM": 1, "BY": 1, "IR": 3}` |
| **Line type mix** | `{"proxy": 2959, "mobile": 626, "home": 444, "dc": 1081}` |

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
