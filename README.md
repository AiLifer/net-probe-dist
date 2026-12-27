# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-27 14:49:39](https://img.shields.io/badge/updated-2026--12--27_14%3A49%3A39-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10019.8s](https://img.shields.io/badge/elapsed-10019.8s-lightgrey)
![profiles: 5161](https://img.shields.io/badge/profiles-5161-blue)
![live_hits: 5161](https://img.shields.io/badge/live__hits-5161-brightgreen)
![live_fail: 90367](https://img.shields.io/badge/live__fail-90367-orange)
![kept: 4442](https://img.shields.io/badge/kept-4442-blue)
![new: 719](https://img.shields.io/badge/new-719-success)
![dropped: 325](https://img.shields.io/badge/dropped-325-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-27 14:49:39 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10019.8s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `399073` |
| **Live PASS (pool hits)** | `5161` |
| **Live FAIL** | `90367` |
| **History retained** | `4442` |
| **New PASS** | `719` |
| **History dropped** | `325` |
| **Previous public** | `4767` |
| **Published profiles (deduped)** | `5161` |
| **Share links (exportable)** | `4869` |
| **YAML proxies (exportable)** | `4869` |
| **Protocol mix** | `{"shadowsocks": 2027, "vmess": 1124, "hysteria2": 60, "vless": 1641, "trojan": 17}` |
| **Country mix** | `{"ES": 71, "US": 2293, "NL": 217, "FR": 366, "PL": 29, "GB": 405, "DE": 284, "FI": 19, "CH": 103, "IE": 38, "TR": 14, "AL": 10, "AT": 24, "UA": 12, "RU": 32, "ZA": 13, "KR": 37, "IT": 86, "JP": 169, "CA": 142, "VN": 7, "RO": 9, "SG": 189, "NZ": 7, "HK": 45, "SE": 78, "MY": 8, "AU": 8, "MD": 9, "EE": 17, "PT": 9, "IL": 16, "BR": 41, "LU": 6, "IS": 9, "LT": 17, "AR": 4, "ID": 9, "NE": 2, "IR": 2, "NG": 6, "KH": 7, "SK": 11, "TM": 8, "BE": 73, "NO": 14, "GR": 4, "HU": 5, "RS": 6, "CZ": 7, "BG": 18, "LV": 19, "AE": 2, "KZ": 6, "HR": 8, "DK": 5, "EG": 7, "TW": 12, "TJ": 7, "CN": 3, "MX": 17, "NP": 6, "IN": 10, "PH": 7, "PE": 7, "LK": 7, "ME": 4, "BH": 1, "SA": 4, "TH": 4, "CO": 6, "OM": 1, "MT": 1, "AM": 1, "CR": 1}` |
| **Line type mix** | `{"proxy": 2827, "mobile": 559, "home": 411, "dc": 1364}` |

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
