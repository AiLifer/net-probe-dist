# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-15 11:59:30](https://img.shields.io/badge/updated-2026--12--15_11%3A59%3A30-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11636.3s](https://img.shields.io/badge/elapsed-11636.3s-lightgrey)
![profiles: 2140](https://img.shields.io/badge/profiles-2140-blue)
![live_hits: 2140](https://img.shields.io/badge/live__hits-2140-brightgreen)
![live_fail: 90177](https://img.shields.io/badge/live__fail-90177-orange)
![kept: 1201](https://img.shields.io/badge/kept-1201-blue)
![new: 939](https://img.shields.io/badge/new-939-success)
![dropped: 162](https://img.shields.io/badge/dropped-162-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-15 11:59:30 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11636.3s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `403713` |
| **Live PASS (pool hits)** | `2140` |
| **Live FAIL** | `90177` |
| **History retained** | `1201` |
| **New PASS** | `939` |
| **History dropped** | `162` |
| **Previous public** | `1363` |
| **Published profiles (deduped)** | `2140` |
| **Share links (exportable)** | `1725` |
| **YAML proxies (exportable)** | `1725` |
| **Protocol mix** | `{"shadowsocks": 410, "vless": 1085, "vmess": 120, "hysteria2": 82, "trojan": 28}` |
| **Country mix** | `{"ES": 19, "NL": 129, "DE": 90, "US": 446, "SE": 18, "PL": 29, "CA": 391, "FI": 11, "CH": 12, "GB": 47, "BG": 11, "JP": 130, "AU": 8, "FR": 57, "IE": 10, "SG": 52, "AL": 3, "HK": 33, "AT": 5, "ZA": 3, "TR": 7, "KR": 17, "LV": 13, "LT": 11, "IT": 26, "IN": 6, "CR": 4, "KZ": 22, "IL": 14, "NE": 5, "AE": 14, "RU": 24, "EE": 5, "CY": 3, "CZ": 2, "GR": 1, "VN": 2, "IR": 2, "UA": 3, "SA": 1, "BR": 13, "TW": 3, "MY": 3, "MT": 1, "NG": 1, "CN": 2, "TH": 1, "RO": 2, "PT": 1, "SK": 3, "MX": 2, "BE": 1, "AR": 1, "SC": 1, "BZ": 2, "DK": 1, "AM": 2, "ID": 1, "MD": 2, "PK": 1}` |
| **Line type mix** | `{"dc": 1106, "mobile": 30, "proxy": 447, "home": 147}` |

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
