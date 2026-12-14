# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-14 14:36:31](https://img.shields.io/badge/updated-2026--12--14_14%3A36%3A31-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11478.6s](https://img.shields.io/badge/elapsed-11478.6s-lightgrey)
![profiles: 1680](https://img.shields.io/badge/profiles-1680-blue)
![live_hits: 1680](https://img.shields.io/badge/live__hits-1680-brightgreen)
![live_fail: 90551](https://img.shields.io/badge/live__fail-90551-orange)
![kept: 863](https://img.shields.io/badge/kept-863-blue)
![new: 817](https://img.shields.io/badge/new-817-success)
![dropped: 165](https://img.shields.io/badge/dropped-165-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-14 14:36:31 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11478.6s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `404184` |
| **Live PASS (pool hits)** | `1680` |
| **Live FAIL** | `90551` |
| **History retained** | `863` |
| **New PASS** | `817` |
| **History dropped** | `165` |
| **Previous public** | `1028` |
| **Published profiles (deduped)** | `1680` |
| **Share links (exportable)** | `1363` |
| **YAML proxies (exportable)** | `1363` |
| **Protocol mix** | `{"vless": 756, "shadowsocks": 410, "vmess": 114, "hysteria2": 60, "trojan": 23}` |
| **Country mix** | `{"DE": 71, "CH": 10, "US": 351, "FI": 11, "GB": 42, "ES": 16, "NL": 124, "FR": 52, "IE": 15, "SG": 44, "SE": 15, "JP": 120, "TR": 7, "RU": 24, "PL": 27, "AT": 2, "ZA": 2, "KR": 13, "LT": 11, "LV": 13, "CA": 247, "IT": 24, "IN": 5, "CR": 1, "HK": 10, "AU": 6, "KZ": 22, "NE": 4, "AE": 14, "MT": 1, "IL": 13, "BG": 8, "CZ": 1, "GR": 1, "VN": 2, "IR": 2, "UA": 1, "BR": 13, "EE": 5, "MY": 2, "SA": 1, "RO": 3, "TW": 1, "AM": 1, "BE": 1, "CY": 1, "SK": 2, "AL": 2, "MD": 1}` |
| **Line type mix** | `{"proxy": 399, "dc": 805, "mobile": 27, "home": 134}` |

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
