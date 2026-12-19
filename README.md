# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-19 09:08:40](https://img.shields.io/badge/updated-2026--12--19_09%3A08%3A40-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11790.8s](https://img.shields.io/badge/elapsed-11790.8s-lightgrey)
![profiles: 3229](https://img.shields.io/badge/profiles-3229-blue)
![live_hits: 3229](https://img.shields.io/badge/live__hits-3229-brightgreen)
![live_fail: 90369](https://img.shields.io/badge/live__fail-90369-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 3229](https://img.shields.io/badge/new-3229-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-19 09:08:40 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11790.8s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `412298` |
| **Live PASS (pool hits)** | `3229` |
| **Live FAIL** | `90369` |
| **History retained** | `0` |
| **New PASS** | `3229` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `3229` |
| **Share links (exportable)** | `3035` |
| **YAML proxies (exportable)** | `3035` |
| **Protocol mix** | `{"vless": 1172, "shadowsocks": 1181, "vmess": 631, "hysteria2": 40, "trojan": 11}` |
| **Country mix** | `{"US": 1444, "DE": 167, "CH": 42, "NL": 189, "MD": 7, "TR": 13, "AR": 3, "ES": 51, "FI": 17, "GB": 167, "LU": 6, "PT": 5, "SG": 86, "SE": 44, "FR": 116, "IE": 23, "AL": 2, "ME": 1, "AT": 17, "HK": 31, "ZA": 5, "BG": 17, "MY": 6, "JP": 116, "CZ": 5, "IS": 8, "RO": 6, "CA": 107, "UA": 7, "PL": 32, "IT": 63, "TM": 7, "BE": 40, "IL": 9, "EG": 4, "EE": 16, "AU": 10, "SK": 7, "TJ": 5, "HR": 4, "LV": 8, "NO": 5, "HU": 2, "LT": 12, "RS": 3, "RU": 18, "GR": 3, "IR": 5, "NE": 1, "BA": 1, "DK": 2, "BR": 5, "KZ": 2, "TW": 5, "KR": 16, "VN": 4, "IN": 10, "TH": 3, "KH": 2, "CO": 2, "AE": 5, "CN": 1, "NP": 2, "LK": 1, "PH": 1, "NZ": 2, "ID": 3, "PE": 1, "SA": 1, "CR": 3, "AM": 1, "BH": 1, "MX": 1, "BY": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 1646, "dc": 1022, "mobile": 242, "home": 129}` |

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
