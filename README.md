# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-16 13:17:24](https://img.shields.io/badge/updated-2026--12--16_13%3A17%3A24-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11722.1s](https://img.shields.io/badge/elapsed-11722.1s-lightgrey)
![profiles: 2130](https://img.shields.io/badge/profiles-2130-blue)
![live_hits: 2130](https://img.shields.io/badge/live__hits-2130-brightgreen)
![live_fail: 90381](https://img.shields.io/badge/live__fail-90381-orange)
![kept: 1381](https://img.shields.io/badge/kept-1381-blue)
![new: 749](https://img.shields.io/badge/new-749-success)
![dropped: 344](https://img.shields.io/badge/dropped-344-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-16 13:17:24 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11722.1s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `404244` |
| **Live PASS (pool hits)** | `2130` |
| **Live FAIL** | `90381` |
| **History retained** | `1381` |
| **New PASS** | `749` |
| **History dropped** | `344` |
| **Previous public** | `1725` |
| **Published profiles (deduped)** | `2130` |
| **Share links (exportable)** | `1747` |
| **YAML proxies (exportable)** | `1747` |
| **Protocol mix** | `{"shadowsocks": 437, "vless": 985, "vmess": 223, "hysteria2": 75, "trojan": 27}` |
| **Country mix** | `{"NL": 128, "US": 446, "ES": 20, "GB": 47, "DE": 84, "IE": 18, "FI": 14, "PL": 36, "CH": 15, "BG": 12, "SG": 73, "SE": 19, "JP": 129, "FR": 49, "AL": 4, "AT": 8, "CA": 383, "HK": 41, "ZA": 3, "TR": 8, "LT": 9, "KR": 16, "LV": 13, "MY": 5, "IT": 24, "CR": 4, "AU": 9, "IL": 13, "EE": 7, "NE": 4, "AE": 10, "IN": 6, "CZ": 3, "CY": 3, "GR": 1, "RU": 23, "VN": 3, "IR": 1, "RO": 3, "UA": 4, "SA": 1, "BR": 10, "TW": 6, "MD": 3, "AR": 2, "TH": 1, "BD": 1, "HR": 2, "EG": 1, "MT": 1, "ID": 6, "AM": 3, "TJ": 2, "CN": 2, "BE": 4, "PT": 1, "SK": 3, "MX": 2, "BA": 1, "DK": 1, "KZ": 1}` |
| **Line type mix** | `{"dc": 1058, "home": 158, "proxy": 503, "mobile": 33}` |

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
