# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-18 09:14:43](https://img.shields.io/badge/updated-2026--12--18_09%3A14%3A43-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11759.0s](https://img.shields.io/badge/elapsed-11759.0s-lightgrey)
![profiles: 2320](https://img.shields.io/badge/profiles-2320-blue)
![live_hits: 2320](https://img.shields.io/badge/live__hits-2320-brightgreen)
![live_fail: 90687](https://img.shields.io/badge/live__fail-90687-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 2320](https://img.shields.io/badge/new-2320-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-18 09:14:43 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11759.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `408285` |
| **Live PASS (pool hits)** | `2320` |
| **Live FAIL** | `90687` |
| **History retained** | `0` |
| **New PASS** | `2320` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `2320` |
| **Share links (exportable)** | `2183` |
| **YAML proxies (exportable)** | `2183` |
| **Protocol mix** | `{"vmess": 372, "shadowsocks": 904, "vless": 853, "hysteria2": 42, "trojan": 12}` |
| **Country mix** | `{"NL": 162, "ES": 35, "US": 916, "FR": 86, "TR": 12, "SG": 81, "FI": 20, "DE": 127, "IE": 25, "CH": 38, "PT": 4, "LU": 4, "GB": 88, "CA": 78, "SE": 26, "ME": 1, "AT": 12, "IR": 3, "ZA": 4, "PL": 29, "KR": 20, "BG": 10, "MY": 5, "JP": 112, "VN": 3, "IT": 42, "HK": 31, "MD": 5, "AU": 8, "IS": 6, "UA": 4, "IL": 10, "BE": 23, "HR": 4, "AR": 3, "TW": 5, "BR": 10, "TH": 2, "EE": 16, "EG": 3, "KZ": 3, "SK": 7, "TJ": 5, "LT": 9, "IN": 7, "RU": 17, "GR": 3, "BA": 1, "TM": 2, "NO": 4, "CN": 3, "RS": 1, "DK": 2, "RO": 4, "CZ": 3, "KH": 1, "AE": 5, "LV": 15, "NP": 1, "LK": 1, "HU": 1, "PH": 1, "NZ": 1, "CO": 1, "ID": 2, "AL": 1, "NE": 2, "SA": 1, "CR": 3, "AM": 1, "BH": 1, "MX": 1, "PK": 1}` |
| **Line type mix** | `{"dc": 736, "proxy": 1174, "mobile": 160, "home": 114}` |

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
