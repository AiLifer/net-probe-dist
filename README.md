# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-26 23:12:56](https://img.shields.io/badge/updated-2026--12--26_23%3A12%3A56-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10102.1s](https://img.shields.io/badge/elapsed-10102.1s-lightgrey)
![profiles: 4489](https://img.shields.io/badge/profiles-4489-blue)
![live_hits: 4489](https://img.shields.io/badge/live__hits-4489-brightgreen)
![live_fail: 92802](https://img.shields.io/badge/live__fail-92802-orange)
![kept: 4070](https://img.shields.io/badge/kept-4070-blue)
![new: 419](https://img.shields.io/badge/new-419-success)
![dropped: 423](https://img.shields.io/badge/dropped-423-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-26 23:12:56 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10102.1s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `404146` |
| **Live PASS (pool hits)** | `4489` |
| **Live FAIL** | `92802` |
| **History retained** | `4070` |
| **New PASS** | `419` |
| **History dropped** | `423` |
| **Previous public** | `4493` |
| **Published profiles (deduped)** | `4489` |
| **Share links (exportable)** | `4392` |
| **YAML proxies (exportable)** | `4392` |
| **Protocol mix** | `{"shadowsocks": 1770, "vless": 1385, "vmess": 1160, "hysteria2": 68, "trojan": 9}` |
| **Country mix** | `{"FR": 300, "ES": 69, "US": 2048, "NL": 201, "DE": 250, "CH": 94, "GB": 361, "FI": 15, "JP": 89, "BG": 21, "PL": 28, "IE": 43, "AL": 10, "AT": 23, "UA": 8, "ZA": 11, "CA": 130, "SE": 73, "RO": 9, "SG": 123, "HK": 32, "CZ": 5, "AU": 8, "MD": 8, "EE": 18, "IS": 8, "IT": 85, "PT": 8, "IL": 17, "LK": 7, "MX": 22, "BR": 24, "LU": 5, "TR": 9, "HR": 8, "AR": 5, "RU": 19, "KR": 27, "SK": 11, "TM": 8, "BE": 76, "NO": 14, "HU": 5, "LT": 17, "RS": 6, "GR": 4, "AE": 2, "KZ": 2, "LV": 7, "KH": 6, "DK": 5, "EG": 7, "ID": 8, "TJ": 7, "TW": 11, "TH": 3, "VN": 7, "NP": 6, "NZ": 7, "MY": 4, "IN": 10, "PH": 6, "NG": 5, "CO": 6, "PE": 7, "NE": 2, "CN": 2, "ME": 4, "IR": 1, "SA": 2}` |
| **Line type mix** | `{"proxy": 2552, "mobile": 500, "dc": 1097, "home": 340}` |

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
