# net-probe-dist

[![publish-dist](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/lazzman/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/lazzman/net-probe-dist?style=flat-square&label=release)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/lazzman/net-probe-dist?style=flat-square&label=released)](https://github.com/lazzman/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/lazzman/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/lazzman/net-probe-dist/releases/latest)
![updated: 2026-12-17 23:50:32](https://img.shields.io/badge/updated-2026--12--17_23%3A50%3A32-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 11802.8s](https://img.shields.io/badge/elapsed-11802.8s-lightgrey)
![profiles: 1794](https://img.shields.io/badge/profiles-1794-blue)
![live_hits: 1794](https://img.shields.io/badge/live__hits-1794-brightgreen)
![live_fail: 91177](https://img.shields.io/badge/live__fail-91177-orange)
![kept: 0](https://img.shields.io/badge/kept-0-blue)
![new: 1794](https://img.shields.io/badge/new-1794-success)
![dropped: 0](https://img.shields.io/badge/dropped-0-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-17 23:50:32 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `11802.8s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `406069` |
| **Live PASS (pool hits)** | `1794` |
| **Live FAIL** | `91177` |
| **History retained** | `0` |
| **New PASS** | `1794` |
| **History dropped** | `0` |
| **Previous public** | `0` |
| **Published profiles (deduped)** | `1794` |
| **Share links (exportable)** | `1713` |
| **YAML proxies (exportable)** | `1713` |
| **Protocol mix** | `{"vless": 486, "shadowsocks": 825, "vmess": 328, "hysteria2": 61, "trojan": 13}` |
| **Country mix** | `{"DE": 88, "US": 684, "NL": 128, "TR": 9, "FI": 11, "ES": 18, "FR": 71, "SG": 72, "CH": 34, "IE": 18, "GB": 70, "CA": 55, "BG": 8, "ZA": 4, "AT": 8, "PL": 24, "MY": 6, "LV": 11, "JP": 105, "IN": 8, "SE": 22, "VN": 3, "AR": 2, "IT": 41, "HK": 33, "MD": 3, "AU": 6, "UA": 2, "PT": 4, "IS": 3, "IL": 11, "EG": 3, "HR": 4, "TW": 7, "TH": 2, "LU": 4, "KZ": 2, "EE": 7, "SK": 7, "BE": 21, "LT": 9, "TJ": 3, "RU": 20, "GR": 3, "IR": 2, "NE": 2, "BA": 1, "NO": 4, "TM": 1, "KR": 17, "BR": 8, "RO": 2, "ID": 4, "DK": 1, "CN": 3, "CZ": 1, "AE": 6, "KH": 1, "RS": 1, "LK": 1, "HU": 1, "PH": 1, "NZ": 1, "CO": 1, "ME": 1, "AL": 1, "SA": 1}` |
| **Line type mix** | `{"proxy": 1036, "dc": 445, "mobile": 138, "home": 97}` |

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
