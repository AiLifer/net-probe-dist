# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-18 15:33:42](https://img.shields.io/badge/updated-2026--12--18_15%3A33%3A42-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11792.7s](https://img.shields.io/badge/elapsed-11792.7s-lightgrey)
![profiles: 2515](https://img.shields.io/badge/profiles-2515-blue)
![live_hits: 2515](https://img.shields.io/badge/live__hits-2515-brightgreen)
![live_fail: 90694](https://img.shields.io/badge/live__fail-90694-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 2515](https://img.shields.io/badge/new-2515-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-18 15:33:42 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11792.7s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `409266` |
| **Live PASS (pool hits)** | `2515` |
| **Live FAIL** | `90694` |
| **History retained** | `0` |
| **New PASS** | `2515` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `2515` |
| **Share links (exportable)** | `2309` |
| **YAML proxies (exportable)** | `2309` |
| **Protocol mix** | `{"shadowsocks": 1038, "vless": 786, "vmess": 424, "hysteria2": 42, "trojan": 19}` |
| **Country mix** | `{"NL": 153, "GB": 108, "US": 1024, "ES": 39, "DE": 133, "FR": 78, "TR": 9, "CA": 93, "IE": 24, "CH": 33, "SG": 80, "LU": 4, "FI": 15, "PT": 4, "SE": 28, "HK": 35, "AL": 2, "ME": 1, "AT": 11, "IR": 3, "ZA": 3, "KR": 17, "MY": 6, "JP": 121, "CZ": 4, "PL": 26, "IT": 38, "BE": 24, "HR": 4, "AR": 2, "BR": 10, "TW": 6, "VN": 3, "MD": 4, "IS": 5, "AU": 7, "TH": 2, "UA": 5, "EE": 12, "BG": 10, "EG": 4, "KZ": 1, "SK": 9, "TJ": 5, "HU": 2, "LT": 9, "RU": 17, "GR": 4, "AE": 6, "IL": 12, "BA": 1, "TM": 3, "NO": 5, "RS": 2, "DK": 1, "RO": 4, "CN": 3, "IN": 8, "NZ": 2, "KH": 1, "PE": 1, "NP": 2, "LK": 1, "PH": 1, "CO": 1, "LV": 11, "ID": 1, "CR": 1, "MT": 1, "NE": 2, "MX": 1, "CY": 2, "AM": 2, "SA": 1}` |
| **Line type mix** | `{"proxy": 1331, "dc": 678, "home": 111, "mobile": 193}` |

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
