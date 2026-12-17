# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-17 16:12:28](https://img.shields.io/badge/updated-2026--12--17_16%3A12%3A28-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11855.5s](https://img.shields.io/badge/elapsed-11855.5s-lightgrey)
![profiles: 1828](https://img.shields.io/badge/profiles-1828-blue)
![live_hits: 1828](https://img.shields.io/badge/live__hits-1828-brightgreen)
![live_fail: 90891](https://img.shields.io/badge/live__fail-90891-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 1828](https://img.shields.io/badge/new-1828-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-17 16:12:28 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11855.5s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `405625` |
| **Live PASS (pool hits)** | `1828` |
| **Live FAIL** | `90891` |
| **History retained** | `0` |
| **New PASS** | `1828` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `1828` |
| **Share links (exportable)** | `1619` |
| **YAML proxies (exportable)** | `1619` |
| **Protocol mix** | `{"shadowsocks": 597, "vless": 638, "vmess": 298, "hysteria2": 71, "trojan": 15}` |
| **Country mix** | `{"GB": 62, "DE": 96, "NL": 120, "US": 599, "CH": 18, "FR": 53, "TR": 11, "ES": 20, "MD": 5, "IE": 23, "CA": 62, "SG": 77, "FI": 15, "EE": 8, "ZA": 4, "AL": 1, "AT": 8, "HK": 34, "KR": 13, "PL": 31, "BG": 11, "MY": 5, "LV": 12, "LT": 14, "JP": 121, "IN": 7, "VN": 3, "CZ": 1, "AU": 7, "IT": 29, "SE": 27, "EG": 3, "HR": 3, "AR": 2, "IS": 1, "KZ": 3, "IL": 8, "AE": 8, "LU": 3, "SK": 6, "BE": 12, "TJ": 3, "GR": 3, "RU": 18, "IR": 2, "NE": 3, "UA": 3, "BA": 1, "NO": 3, "PT": 2, "CO": 1, "ID": 5, "PH": 1, "DK": 1, "BR": 8, "RO": 2, "TW": 6, "HU": 1, "TH": 2, "CN": 2, "LK": 1, "NZ": 1, "CR": 3, "MT": 1, "CY": 1, "SA": 1}` |
| **Line type mix** | `{"proxy": 914, "dc": 566, "home": 85, "mobile": 56}` |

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
