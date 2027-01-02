# net-probe-dist

[![publish-dist](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml/badge.svg)](https://github.com/AiLifer/net-probe-dist/actions/workflows/publish-dist.yml)
[![release](https://img.shields.io/github/v/release/AiLifer/net-probe-dist?style=flat-square&label=release)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![release-date](https://img.shields.io/github/release-date/AiLifer/net-probe-dist?style=flat-square&label=released)](https://github.com/AiLifer/net-probe-dist/releases/latest)
[![downloads](https://img.shields.io/github/downloads/AiLifer/net-probe-dist/total?style=flat-square&label=downloads)](https://github.com/AiLifer/net-probe-dist/releases/latest)
![updated: 2027-01-02 15:33:59](https://img.shields.io/badge/updated-2027--01--02_15%3A33%3A59-informational?logo=github&logoColor=white)
![result: success](https://img.shields.io/badge/result-success-brightgreen?logo=githubactions&logoColor=white)
![workers: 24](https://img.shields.io/badge/workers-24-blueviolet)
![elapsed: 10506.6s](https://img.shields.io/badge/elapsed-10506.6s-lightgrey)
![profiles: 5327](https://img.shields.io/badge/profiles-5327-blue)
![live_hits: 5327](https://img.shields.io/badge/live__hits-5327-brightgreen)
![live_fail: 95151](https://img.shields.io/badge/live__fail-95151-orange)
![kept: 4759](https://img.shields.io/badge/kept-4759-blue)
![new: 568](https://img.shields.io/badge/new-568-success)
![dropped: 321](https://img.shields.io/badge/dropped-321-important)


Lab CI utility: periodic **HTTP reachability probes** over public endpoint lists, then publish **encoded profile packages**.

Packages are attached to **GitHub Releases** (not stored in git history).

## Status

| Field | Value |
| --- | --- |
| **Last update** | `2027-01-02 15:33:59 CST` |
| **Timezone** | `Asia/Shanghai (UTC+8)` |
| **Workflow result** | `success` |
| **Workers** | `24` |
| **Elapsed** | `10506.6s` |
| **Probe mode** | `accumulate_full_no_sample` |
| **Candidates (unique)** | `423437` |
| **Live PASS (pool hits)** | `5327` |
| **Live FAIL** | `95151` |
| **History retained** | `4759` |
| **New PASS** | `568` |
| **History dropped** | `321` |
| **Previous public** | `5080` |
| **Published profiles (deduped)** | `5327` |
| **Share links (exportable)** | `5010` |
| **YAML proxies (exportable)** | `5010` |
| **Protocol mix** | `{"shadowsocks": 1909, "vmess": 1339, "vless": 1690, "hysteria2": 61, "trojan": 11}` |
| **Country mix** | `{"US": 2275, "DE": 339, "NL": 200, "SG": 147, "AT": 30, "CA": 128, "IL": 12, "ES": 71, "IE": 19, "GB": 473, "FR": 388, "BR": 43, "FI": 27, "AL": 13, "JP": 194, "HK": 69, "KR": 46, "PL": 50, "BG": 18, "LV": 32, "NZ": 7, "MX": 21, "SE": 81, "MY": 7, "AU": 5, "MD": 9, "CH": 65, "PT": 9, "IT": 123, "NG": 7, "LK": 8, "RO": 10, "IS": 8, "BE": 83, "LU": 10, "RU": 41, "KZ": 6, "EE": 16, "AE": 2, "TR": 12, "CO": 6, "NO": 15, "HU": 5, "CL": 1, "PH": 8, "GR": 6, "VN": 8, "UA": 9, "TJ": 8, "LT": 18, "TM": 8, "CZ": 6, "TW": 11, "ID": 8, "NP": 6, "KH": 7, "ZA": 12, "PE": 7, "HR": 8, "AR": 6, "ME": 3, "SA": 5, "BH": 1, "IN": 13, "OM": 3, "SK": 9, "DK": 5, "EG": 7, "RS": 7, "TH": 1, "CN": 2, "IR": 1, "BZ": 1, "AM": 1, "CR": 1}` |
| **Line type mix** | `{"proxy": 2989, "dc": 1235, "mobile": 619, "home": 484}` |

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
