# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-19 15:24:16](https://img.shields.io/badge/updated-2026--12--19_15%3A24%3A16-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11783.0s](https://img.shields.io/badge/elapsed-11783.0s-lightgrey)
![profiles: 3134](https://img.shields.io/badge/profiles-3134-blue)
![live_hits: 3134](https://img.shields.io/badge/live__hits-3134-brightgreen)
![live_fail: 90356](https://img.shields.io/badge/live__fail-90356-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 3134](https://img.shields.io/badge/new-3134-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-19 15:24:16 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11783.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `410504` |
| **Live PASS (pool hits)** | `3134` |
| **Live FAIL** | `90356` |
| **History retained** | `0` |
| **New PASS** | `3134` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `3134` |
| **Share links (exportable)** | `2916` |
| **YAML proxies (exportable)** | `2916` |
| **Protocol mix** | `{"shadowsocks": 1218, "vmess": 666, "vless": 976, "hysteria2": 42, "trojan": 14}` |
| **Country mix** | `{"NL": 173, "GB": 176, "CH": 40, "DE": 170, "US": 1339, "MD": 7, "TR": 11, "PT": 5, "IT": 65, "FR": 102, "FI": 13, "ES": 61, "IE": 23, "AR": 3, "RO": 5, "SG": 82, "SE": 44, "AL": 1, "ME": 1, "AT": 15, "ZA": 6, "MY": 4, "JP": 134, "VN": 4, "AU": 8, "IS": 7, "CA": 113, "UA": 6, "TM": 7, "BE": 43, "BG": 12, "HR": 4, "PL": 28, "CZ": 5, "EE": 12, "EG": 5, "IL": 9, "HK": 32, "KZ": 2, "KR": 15, "NE": 2, "LU": 6, "SK": 7, "TJ": 5, "NO": 7, "LV": 6, "LT": 12, "HU": 2, "RS": 3, "IN": 10, "RU": 16, "GR": 3, "AE": 6, "IR": 2, "BA": 1, "TW": 7, "ID": 2, "CN": 1, "BR": 6, "NP": 2, "DK": 1, "MX": 2, "NZ": 4, "TH": 2, "KH": 2, "LK": 1, "PH": 1, "CO": 2, "PE": 1, "CR": 3, "MT": 1, "CY": 2, "SA": 1}` |
| **Line type mix** | `{"proxy": 1685, "dc": 877, "mobile": 242, "home": 117}` |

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
