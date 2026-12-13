# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-13 23:14:38](https://img.shields.io/badge/updated-2026--12--13_23%3A14%3A38-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11803.7s](https://img.shields.io/badge/elapsed-11803.7s-lightgrey)
![profiles: 1235](https://img.shields.io/badge/profiles-1235-blue)
![live_hits: 1235](https://img.shields.io/badge/live__hits-1235-brightgreen)
![live_fail: 91335](https://img.shields.io/badge/live__fail-91335-orange)
![kept: 865](https://img.shields.io/badge/kept-865-blue)
![new: 370](https://img.shields.io/badge/new-370-success)
![dropped: 524](https://img.shields.io/badge/dropped-524-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-13 23:14:38 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11803.7s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `405838` |
| **Live PASS (pool hits)** | `1235` |
| **Live FAIL** | `91335` |
| **History retained** | `865` |
| **New PASS** | `370` |
| **History dropped** | `524` |
| **Previous public** | `1389` |
| **Published profiles (deduped)** | `1235` |
| **Share links (exportable)** | `1028` |
| **YAML proxies (exportable)** | `1028` |
| **Protocol mix** | `{"vless": 432, "vmess": 133, "shadowsocks": 392, "hysteria2": 59, "trojan": 12}` |
| **Country mix** | `{"NL": 111, "AT": 2, "DE": 63, "US": 233, "CH": 10, "ES": 13, "FI": 14, "SG": 38, "PL": 21, "IE": 10, "SE": 13, "GB": 39, "JP": 106, "RU": 24, "FR": 45, "TR": 5, "AL": 4, "IR": 2, "HK": 9, "ZA": 2, "KR": 9, "LV": 10, "LT": 10, "IN": 5, "IT": 25, "CA": 113, "AU": 6, "NE": 5, "AE": 11, "IL": 9, "BG": 10, "CZ": 1, "GR": 1, "KZ": 19, "VN": 2, "BR": 13, "MY": 2, "RO": 3, "EE": 3, "NG": 1, "SK": 3, "AM": 1, "BE": 1, "CY": 1, "SA": 1}` |
| **Line type mix** | `{"dc": 499, "proxy": 394, "mobile": 33, "home": 103}` |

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
