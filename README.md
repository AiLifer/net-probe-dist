# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2026-12-25 00:36:12](https://img.shields.io/badge/updated-2026--12--25_00%3A36%3A12-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10255.0s](https://img.shields.io/badge/elapsed-10255.0s-lightgrey)
![profiles: 4324](https://img.shields.io/badge/profiles-4324-blue)
![live_hits: 4324](https://img.shields.io/badge/live__hits-4324-brightgreen)
![live_fail: 93923](https://img.shields.io/badge/live__fail-93923-orange)
![kept: 2399](https://img.shields.io/badge/kept-2399-blue)
![new: 1925](https://img.shields.io/badge/new-1925-success)
![dropped: 415](https://img.shields.io/badge/dropped-415-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2026-12-25 00:36:12 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10255.0s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `416784` |
| **Live PASS (pool hits)** | `4324` |
| **Live FAIL** | `93923` |
| **History retained** | `2399` |
| **New PASS** | `1925` |
| **History dropped** | `415` |
| **Previous public** | `2814` |
| **Published profiles (deduped)** | `4324` |
| **Share links (exportable)** | `4256` |
| **YAML proxies (exportable)** | `4256` |
| **Protocol mix** | `{"shadowsocks": 1710, "vmess": 1146, "vless": 1344, "trojan": 13, "hysteria2": 43}` |
| **Country mix** | `{"DE": 152, "NL": 158, "RO": 7, "ZZ": 1441, "US": 1331, "CH": 54, "GB": 190, "IE": 15, "FI": 14, "FR": 183, "JP": 89, "ES": 55, "BG": 14, "PL": 24, "HK": 26, "AL": 10, "AT": 17, "IT": 56, "BR": 7, "SG": 84, "CZ": 4, "AU": 9, "MD": 5, "IS": 7, "VN": 4, "CA": 79, "PT": 5, "SE": 38, "MX": 14, "EE": 7, "LU": 6, "TR": 7, "IL": 9, "UA": 4, "HR": 5, "EG": 5, "AR": 3, "KR": 17, "AE": 2, "SK": 8, "TM": 7, "BE": 48, "NO": 8, "HU": 2, "LV": 10, "LT": 12, "RS": 7, "ZA": 5, "TJ": 6, "NP": 6, "CO": 2, "TW": 9, "NZ": 8, "MY": 2, "IN": 8, "KH": 2, "ID": 3, "PH": 2, "GR": 2, "RU": 5, "DK": 1, "LK": 1, "SA": 2, "PE": 1}` |
| **Line type mix** | `{"dc": 599, "proxy": 1764, "unknown": 1441, "mobile": 364, "home": 156}` |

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
