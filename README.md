# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-18 23:31:40](https://img.shields.io/badge/updated-2026--12--18_23%3A31%3A40-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11888.4s](https://img.shields.io/badge/elapsed-11888.4s-lightgrey)
![profiles: 2628](https://img.shields.io/badge/profiles-2628-blue)
![live_hits: 2628](https://img.shields.io/badge/live__hits-2628-brightgreen)
![live_fail: 91030](https://img.shields.io/badge/live__fail-91030-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 2628](https://img.shields.io/badge/new-2628-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-18 23:31:40 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11888.4s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `410223` |
| **Live PASS (pool hits)** | `2628` |
| **Live FAIL** | `91030` |
| **History retained** | `0` |
| **New PASS** | `2628` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `2628` |
| **Share links (exportable)** | `2459` |
| **YAML proxies (exportable)** | `2459` |
| **Protocol mix** | `{"shadowsocks": 1221, "vmess": 492, "vless": 689, "hysteria2": 44, "trojan": 13}` |
| **Country mix** | `{"US": 1152, "NL": 147, "DE": 143, "GB": 146, "CH": 35, "FI": 13, "SG": 75, "ES": 38, "TR": 12, "PT": 5, "FR": 88, "IE": 18, "SE": 31, "AT": 12, "AL": 2, "ME": 1, "HK": 29, "IR": 1, "ZA": 3, "BG": 9, "KR": 17, "MY": 5, "JP": 106, "CZ": 3, "CA": 77, "PL": 27, "IT": 46, "BE": 38, "HR": 4, "AR": 3, "BR": 10, "TW": 7, "VN": 3, "MD": 5, "IS": 6, "AU": 7, "TH": 2, "UA": 3, "EE": 13, "EG": 4, "LU": 5, "SK": 6, "TJ": 6, "HU": 2, "RU": 15, "AE": 4, "IL": 10, "BA": 1, "TM": 5, "NO": 6, "LT": 10, "RS": 3, "DK": 1, "CN": 2, "RO": 4, "KZ": 1, "IN": 8, "KH": 1, "PE": 1, "LV": 10, "GR": 2, "NP": 2, "LK": 1, "PH": 1, "NZ": 2, "CO": 1, "ID": 1, "NE": 1, "SA": 1}` |
| **Line type mix** | `{"mobile": 268, "proxy": 1504, "dc": 570, "home": 117}` |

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
