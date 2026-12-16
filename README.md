# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-17 04:09:45](https://img.shields.io/badge/updated-2026--12--17_04%3A09%3A45-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11943.7s](https://img.shields.io/badge/elapsed-11943.7s-lightgrey)
![profiles: 1350](https://img.shields.io/badge/profiles-1350-blue)
![live_hits: 1350](https://img.shields.io/badge/live__hits-1350-brightgreen)
![live_fail: 91239](https://img.shields.io/badge/live__fail-91239-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 1350](https://img.shields.io/badge/new-1350-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-17 04:09:45 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11943.7s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `403612` |
| **Live PASS (pool hits)** | `1350` |
| **Live FAIL** | `91239` |
| **History retained** | `0` |
| **New PASS** | `1350` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `1350` |
| **Share links (exportable)** | `1244` |
| **YAML proxies (exportable)** | `1244` |
| **Protocol mix** | `{"shadowsocks": 440, "vmess": 249, "vless": 475, "hysteria2": 67, "trojan": 13}` |
| **Country mix** | `{"CH": 14, "DE": 73, "US": 373, "NL": 114, "SG": 65, "ES": 13, "FI": 14, "IE": 14, "BG": 17, "GB": 48, "FR": 45, "CA": 48, "AT": 6, "AL": 2, "ZA": 3, "PL": 43, "MY": 2, "JP": 100, "IN": 7, "SE": 17, "TW": 4, "VN": 3, "MD": 3, "CZ": 2, "TH": 1, "IT": 26, "EG": 2, "HR": 3, "AR": 2, "AU": 7, "UA": 2, "IS": 1, "IL": 16, "HK": 35, "KR": 12, "LV": 14, "AE": 6, "NE": 3, "TR": 9, "LU": 1, "NO": 2, "TJ": 2, "RU": 20, "LT": 9, "IR": 1, "PT": 1, "LK": 1, "BE": 10, "PH": 1, "BR": 7, "NP": 1, "EE": 7, "ID": 4, "RO": 1, "BA": 1, "CN": 2, "HU": 1, "GR": 1, "SK": 2, "AM": 1, "SA": 1}` |
| **Line type mix** | `{"proxy": 743, "dc": 380, "mobile": 20, "home": 103}` |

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
