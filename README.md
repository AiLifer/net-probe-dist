# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-26 09:10:47](https://img.shields.io/badge/updated-2026--12--26_09%3A10%3A47-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9517.1s](https://img.shields.io/badge/elapsed-9517.1s-lightgrey)
![profiles: 4983](https://img.shields.io/badge/profiles-4983-blue)
![live_hits: 4984](https://img.shields.io/badge/live__hits-4984-brightgreen)
![live_fail: 92698](https://img.shields.io/badge/live__fail-92698-orange)
![kept: 3951](https://img.shields.io/badge/kept-3951-blue)
![new: 1033](https://img.shields.io/badge/new-1033-success)
![dropped: 183](https://img.shields.io/badge/dropped-183-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-26 09:10:47 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9517.1s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `390875` |
| **Live PASS (pool hits)** | `4984` |
| **Live FAIL** | `92698` |
| **History retained** | `3951` |
| **New PASS** | `1033` |
| **History dropped** | `183` |
| **Previous public** | `4134` |
| **Published profiles (deduped)** | `4983` |
| **Share links (exportable)** | `4795` |
| **YAML proxies (exportable)** | `4795` |
| **Protocol mix** | `{"shadowsocks": 1798, "vless": 1885, "vmess": 1041, "hysteria2": 61, "trojan": 10}` |
| **Country mix** | `{"NL": 220, "FR": 309, "US": 2354, "DE": 290, "IE": 52, "ES": 77, "CH": 91, "FI": 21, "GB": 349, "CA": 151, "HK": 38, "SG": 122, "TW": 11, "KR": 36, "JP": 135, "PL": 31, "RU": 31, "SE": 79, "IT": 86, "BR": 21, "VN": 7, "NP": 6, "RO": 9, "NZ": 7, "MX": 13, "MY": 5, "CZ": 7, "AT": 22, "IN": 10, "AU": 8, "MD": 10, "EE": 21, "LU": 6, "IS": 10, "KH": 6, "TR": 11, "IL": 15, "SK": 11, "UA": 14, "PT": 6, "TM": 8, "PH": 6, "ZA": 10, "NG": 5, "CO": 5, "BE": 65, "BG": 17, "PE": 7, "HR": 6, "ID": 7, "AR": 6, "LK": 7, "ME": 4, "AL": 10, "KZ": 4, "NE": 2, "AE": 2, "TJ": 8, "DK": 6, "NO": 12, "GR": 2, "HU": 3, "LV": 19, "EG": 6, "LT": 25, "RS": 7, "BA": 1, "CN": 3, "TH": 2, "SA": 2, "CR": 2, "MT": 1, "AM": 2, "BH": 1, "BY": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 2642, "mobile": 486, "home": 272, "dc": 1583}` |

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
