# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-25 22:51:21](https://img.shields.io/badge/updated-2026--12--25_22%3A51%3A21-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 6789.0s](https://img.shields.io/badge/elapsed-6789.0s-lightgrey)
![profiles: 4184](https://img.shields.io/badge/profiles-4184-blue)
![live_hits: 4184](https://img.shields.io/badge/live__hits-4184-brightgreen)
![live_fail: 53086](https://img.shields.io/badge/live__fail-53086-orange)
![kept: 3898](https://img.shields.io/badge/kept-3898-blue)
![new: 286](https://img.shields.io/badge/new-286-success)
![dropped: 434](https://img.shields.io/badge/dropped-434-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-25 22:51:21 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `6789.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `162425` |
| **Live PASS (pool hits)** | `4184` |
| **Live FAIL** | `53086` |
| **History retained** | `3898` |
| **New PASS** | `286` |
| **History dropped** | `434` |
| **Previous public** | `4332` |
| **Published profiles (deduped)** | `4184` |
| **Share links (exportable)** | `4134` |
| **YAML proxies (exportable)** | `4134` |
| **Protocol mix** | `{"shadowsocks": 1722, "vmess": 1021, "vless": 1341, "hysteria2": 39, "trojan": 11}` |
| **Country mix** | `{"NL": 179, "ES": 61, "RO": 8, "US": 1962, "FI": 18, "FR": 297, "DE": 222, "GB": 319, "CH": 84, "BG": 14, "PL": 25, "AU": 7, "IE": 38, "HK": 26, "AL": 10, "AT": 19, "SE": 67, "ZA": 10, "IT": 81, "JP": 90, "CA": 123, "VN": 7, "SG": 106, "MX": 14, "BR": 19, "CZ": 5, "MD": 9, "EE": 14, "IS": 9, "PT": 6, "IL": 10, "LK": 7, "LU": 6, "TR": 9, "HR": 6, "AR": 5, "RU": 25, "SK": 11, "TM": 8, "KR": 21, "BE": 67, "NO": 12, "HU": 4, "LV": 11, "LT": 18, "RS": 6, "GR": 3, "AE": 2, "KZ": 2, "UA": 7, "KH": 5, "DK": 5, "TJ": 7, "EG": 5, "CN": 2, "TW": 9, "NP": 6, "NZ": 7, "MY": 5, "IN": 10, "PH": 6, "NG": 4, "PE": 7, "ID": 5, "AM": 1, "CO": 5, "NE": 1, "IR": 1, "SA": 2, "BA": 1, "TH": 1}` |
| **Line type mix** | `{"proxy": 2463, "dc": 1015, "mobile": 472, "home": 234}` |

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
| `fsl64` | encoded blob | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fsl64 |
| `fslyaml` | YAML pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslyaml |
| `fslsb` | JSON runtime pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslsb |
| `fslyamlcomp` | legacy YAML pack | https://github.com/AiLifer/net-probe-dist/releases/latest/download/fslyamlcomp |
| manifest | build metadata | https://github.com/AiLifer/net-probe-dist/releases/latest/download/manifest.json |

Release page: https://github.com/AiLifer/net-probe-dist/releases/latest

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
