# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-30 01:13:46](https://img.shields.io/badge/updated-2026--12--30_01%3A13%3A46-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9860.1s](https://img.shields.io/badge/elapsed-9860.1s-lightgrey)
![profiles: 5112](https://img.shields.io/badge/profiles-5112-blue)
![live_hits: 5112](https://img.shields.io/badge/live__hits-5112-brightgreen)
![live_fail: 94466](https://img.shields.io/badge/live__fail-94466-orange)
![kept: 4813](https://img.shields.io/badge/kept-4813-blue)
![new: 299](https://img.shields.io/badge/new-299-success)
![dropped: 784](https://img.shields.io/badge/dropped-784-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-30 01:13:46 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9860.1s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `428853` |
| **Live PASS (pool hits)** | `5112` |
| **Live FAIL** | `94466` |
| **History retained** | `4813` |
| **New PASS** | `299` |
| **History dropped** | `784` |
| **Previous public** | `5597` |
| **Published profiles (deduped)** | `5112` |
| **Share links (exportable)** | `5007` |
| **YAML proxies (exportable)** | `5007` |
| **Protocol mix** | `{"shadowsocks": 2014, "hysteria2": 62, "vmess": 1338, "vless": 1582, "trojan": 11}` |
| **Country mix** | `{"ES": 67, "NL": 243, "CH": 125, "US": 2173, "GB": 461, "DE": 311, "JP": 95, "FR": 408, "FI": 14, "IL": 13, "IE": 32, "KR": 43, "ME": 4, "AL": 11, "AT": 27, "RU": 28, "ZA": 13, "VN": 8, "KZ": 5, "SE": 89, "RO": 10, "SG": 143, "HK": 36, "CZ": 7, "MY": 7, "MD": 8, "EE": 15, "IS": 9, "CA": 120, "IT": 110, "PT": 9, "SK": 11, "NG": 9, "BE": 84, "LU": 10, "BR": 49, "TR": 12, "BG": 18, "PL": 28, "EG": 7, "TW": 11, "LV": 21, "SA": 4, "IR": 2, "UA": 9, "NO": 14, "GR": 5, "HU": 5, "LT": 17, "RS": 7, "AR": 6, "TH": 4, "HR": 8, "KH": 7, "DK": 5, "TJ": 8, "TM": 8, "CN": 3, "AU": 5, "MX": 22, "NZ": 8, "NP": 6, "PH": 7, "CO": 6, "PE": 7, "ID": 8, "LK": 8, "BH": 1, "IN": 13, "AE": 1, "OM": 1, "NE": 1, "BY": 1, "AM": 1}` |
| **Line type mix** | `{"proxy": 3010, "mobile": 632, "home": 405, "dc": 1065}` |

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
