# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-25 09:14:11](https://img.shields.io/badge/updated-2026--12--25_09%3A14%3A11-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 9532.4s](https://img.shields.io/badge/elapsed-9532.4s-lightgrey)
![profiles: 4690](https://img.shields.io/badge/profiles-4690-blue)
![live_hits: 4691](https://img.shields.io/badge/live__hits-4691-brightgreen)
![live_fail: 93839](https://img.shields.io/badge/live__fail-93839-orange)
![kept: 3927](https://img.shields.io/badge/kept-3927-blue)
![new: 764](https://img.shields.io/badge/new-764-success)
![dropped: 329](https://img.shields.io/badge/dropped-329-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-25 09:14:11 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `9532.4s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `415099` |
| **Live PASS (pool hits)** | `4691` |
| **Live FAIL** | `93839` |
| **History retained** | `3927` |
| **New PASS** | `764` |
| **History dropped** | `329` |
| **Previous public** | `4256` |
| **Published profiles (deduped)** | `4690` |
| **Share links (exportable)** | `4522` |
| **YAML proxies (exportable)** | `4522` |
| **Protocol mix** | `{"shadowsocks": 1728, "vmess": 1063, "vless": 1677, "hysteria2": 41, "trojan": 13}` |
| **Country mix** | `{"FR": 307, "NL": 212, "CH": 95, "US": 2079, "GB": 340, "DE": 269, "ES": 74, "IE": 51, "FI": 26, "RO": 9, "BG": 19, "PL": 34, "ME": 2, "AL": 9, "AT": 22, "SE": 97, "ZA": 11, "KR": 27, "IT": 99, "JP": 143, "VN": 6, "SG": 116, "NZ": 7, "MX": 17, "HK": 43, "CZ": 7, "MY": 5, "EE": 28, "IS": 10, "CA": 148, "PT": 6, "IL": 10, "BR": 10, "AU": 13, "MD": 11, "LU": 7, "TR": 12, "NO": 12, "HR": 5, "AR": 6, "RU": 28, "TH": 3, "SK": 10, "TM": 8, "DK": 6, "BE": 69, "HU": 4, "LV": 14, "LT": 21, "RS": 5, "IN": 9, "GR": 3, "KH": 5, "NP": 6, "TJ": 7, "EG": 7, "CN": 3, "TW": 10, "UA": 15, "PH": 6, "NG": 3, "CO": 6, "PE": 7, "LK": 7, "NE": 3, "ID": 6, "AE": 2, "KZ": 2, "BA": 1, "IR": 2, "SA": 2, "CR": 1, "AM": 2, "BH": 1, "BY": 1, "PK": 1}` |
| **Line type mix** | `{"proxy": 2613, "mobile": 449, "dc": 1362, "home": 266}` |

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
