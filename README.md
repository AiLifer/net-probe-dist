# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-19 22:56:44](https://img.shields.io/badge/updated-2026--12--19_22%3A56%3A44-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11805.5s](https://img.shields.io/badge/elapsed-11805.5s-lightgrey)
![profiles: 2890](https://img.shields.io/badge/profiles-2890-blue)
![live_hits: 2890](https://img.shields.io/badge/live__hits-2890-brightgreen)
![live_fail: 90874](https://img.shields.io/badge/live__fail-90874-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 2890](https://img.shields.io/badge/new-2890-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-19 22:56:44 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11805.5s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `412452` |
| **Live PASS (pool hits)** | `2890` |
| **Live FAIL** | `90874` |
| **History retained** | `0` |
| **New PASS** | `2890` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `2890` |
| **Share links (exportable)** | `2814` |
| **YAML proxies (exportable)** | `2814` |
| **Protocol mix** | `{"vmess": 634, "shadowsocks": 1305, "vless": 818, "hysteria2": 42, "trojan": 15}` |
| **Country mix** | `{"US": 1246, "CH": 54, "DE": 158, "NL": 160, "PL": 31, "ES": 55, "TR": 9, "FR": 125, "FI": 10, "IE": 23, "GB": 181, "MD": 5, "AR": 3, "PT": 5, "SG": 75, "SE": 38, "ME": 1, "AT": 18, "IR": 1, "ZA": 7, "AL": 1, "MY": 6, "JP": 117, "VN": 4, "AU": 8, "IS": 7, "CA": 86, "RO": 7, "IT": 60, "UA": 5, "TM": 7, "BE": 50, "BG": 13, "HR": 5, "CZ": 4, "IL": 8, "EG": 5, "EE": 9, "HK": 30, "KR": 14, "LU": 7, "SK": 8, "TJ": 6, "NO": 7, "HU": 2, "LV": 9, "LT": 14, "RS": 4, "IN": 10, "RU": 15, "AE": 4, "KZ": 19, "BA": 1, "TW": 8, "ID": 3, "CN": 1, "BR": 6, "NP": 2, "DK": 1, "MX": 1, "NZ": 4, "TH": 2, "KH": 2, "PE": 1, "PH": 2, "GR": 2, "LK": 1, "CO": 2, "AM": 1, "ZZ": 18, "SA": 1}` |
| **Line type mix** | `{"proxy": 1737, "mobile": 257, "dc": 708, "home": 95, "unknown": 18}` |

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
| `fsl64` | encoded blob | https://github.com/lazzman/net-probe-dist/releases/latest/download/fsl64 |
| `fslyaml` | YAML pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslyaml |
| `fslsb` | JSON runtime pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslsb |
| `fslyamlcomp` | legacy YAML pack | https://github.com/lazzman/net-probe-dist/releases/latest/download/fslyamlcomp |
| manifest | build metadata | https://github.com/lazzman/net-probe-dist/releases/latest/download/manifest.json |

Release page: https://github.com/lazzman/net-probe-dist/releases/latest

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
