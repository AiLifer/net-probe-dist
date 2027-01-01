# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2027-01-01 09:59:36](https://img.shields.io/badge/updated-2027--01--01_09%3A59%3A36-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10166.2s](https://img.shields.io/badge/elapsed-10166.2s-lightgrey)
![profiles: 5252](https://img.shields.io/badge/profiles-5252-blue)
![live_hits: 5254](https://img.shields.io/badge/live__hits-5254-brightgreen)
![live_fail: 95334](https://img.shields.io/badge/live__fail-95334-orange)
![kept: 4603](https://img.shields.io/badge/kept-4603-blue)
![new: 651](https://img.shields.io/badge/new-651-success)
![dropped: 195](https://img.shields.io/badge/dropped-195-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2027-01-01 09:59:36 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10166.2s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `433703` |
| **Live PASS (pool hits)** | `5254` |
| **Live FAIL** | `95334` |
| **History retained** | `4603` |
| **New PASS** | `651` |
| **History dropped** | `195` |
| **Previous public** | `4798` |
| **Published profiles (deduped)** | `5252` |
| **Share links (exportable)** | `5027` |
| **YAML proxies (exportable)** | `5027` |
| **Protocol mix** | `{"shadowsocks": 1913, "vless": 1748, "vmess": 1309, "hysteria2": 51, "trojan": 6}` |
| **Country mix** | `{"ES": 76, "NL": 247, "US": 2318, "DE": 300, "FR": 395, "GB": 457, "AT": 32, "FI": 24, "JP": 111, "IE": 21, "HK": 43, "ME": 3, "AL": 13, "ZA": 12, "CH": 68, "KR": 42, "PL": 43, "BG": 25, "LV": 26, "VN": 7, "SE": 78, "CZ": 6, "MY": 8, "EE": 14, "IS": 10, "CA": 165, "IT": 114, "NG": 7, "IL": 11, "SG": 103, "LK": 8, "RO": 12, "MX": 23, "MD": 11, "PT": 9, "BE": 83, "RU": 32, "TW": 15, "SA": 4, "TR": 12, "LU": 11, "CO": 6, "NO": 15, "HU": 5, "AR": 6, "CL": 1, "PH": 8, "GR": 6, "KZ": 8, "SK": 11, "UA": 10, "IR": 1, "TJ": 8, "LT": 18, "HR": 8, "IN": 15, "KH": 7, "NP": 6, "BR": 40, "CN": 3, "AU": 7, "TM": 8, "DK": 5, "ID": 9, "NZ": 8, "PE": 7, "EG": 7, "RS": 7, "BH": 2, "AE": 2, "OM": 1, "CR": 1, "TH": 1, "NE": 1, "BY": 1, "BA": 1, "AM": 1, "CY": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 2946, "mobile": 613, "dc": 1298, "home": 395}` |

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
