# 仓库体积清理清单

## 已执行 · 2026-12-08

用户授权发布前清理。按完整inventory与现有发布页面/脚本/样式/SVG引用关系，先备份并逐文件校验后移除1954个旧runtime文件，357,275,980字节；原始资料、烘焙源数据、历史报告与旧媒体链接保持。当前runtime只剩2063项426,050,882字节；重新构建、完整资源契约与零候选dry-run通过。没有重写Git历史，不把清理量解释为首开流量或.git体积下降。

恢复备份在`C:/PHMT/work/release-v1.2-20261208/obsolete-runtime.zip`，不发布。维护工具`scripts/prune_runtime.py`默认只读，--apply必须指定work中的新备份。[本轮发布记录](RELEASE_V1_2.md)与[公开清理清单](https://aimspike.github.io/HangZhouPHMT/quality-report/release-v1-2-20261208/)。下方12-04测量仅保留历史背景，不代表当前数量或另需逐项确认的本轮授权。

生成日期：2026-12-04。**本文件只做测量和分类，不代表已执行任何删除。** 需要你逐项划定后再动手。

## 现状

| 位置 | 体积 | 说明 |
| --- | ---: | --- |
| `docs/` | 1.4 GB | GitHub Pages 发布目录，**超出官方约 1 GB 的站点软上限** |
| ├ `docs/runtime/` | 631 MB | 按内容 hash 的运行资源，其中 **215.4 MB 未被清单引用** |
| ├ `docs/quality-report/` | 381 MB | 37 份报告的页面与截图 |
| ├ `docs/library/` | 273 MB | 图册在线版，与 `references/phmt/` 内容重复 |
| └ `docs/promo/` | 51 MB | 多个版本的宣传视频与六宫格 |
| `.git/` | 3.6 GB | 历史对象；上述内容全部进过版本库 |
| `assets/` | 648 MB | 烘焙 PNG、模型、宣传素材原件 |
| `references/` | 279 MB | 原始图纸与资料 |
| `validation/` | 148 MB | 933 个验证脚本、JSON 与 WebP |

## 建议按风险从低到高处理

### A. 未被引用的 runtime 资源（215.4 MB，风险最低）

`docs/runtime/` 共 3679 个文件，而 `docs/resource-inventory.json` 只引用 2063 个，其余 1616 个是历次构建遗留的旧 hash。它们**不会被任何入口请求**，删除不影响在线应用；清单与资源完整性可用 `validation/verify_resource_packages.py --content-only` 复验。

完整文件名清单在 `work/_orphans.txt`（未提交）。建议同时在构建流程里加一步清理，避免再次堆积。

### B. `docs/library/` 与 `references/phmt/` 重复（273 MB）

在线图册由 `scripts/build_*` 系列从 `references/phmt/` 生成。可以改为在 Pages 装配时生成，而不是把两份都提交。需确认 `assemble_pages.py` 的装配步骤能承接。

| 子目录 | 体积 |
| --- | ---: |
| `window-change-2025` | 80 MB |
| `plan-review-20261201` | 67 MB |
| `current-atlas-20261202` | 43 MB |
| `phmt-drawings` | 31 MB |
| `room-plans-2025` | 22 MB |
| `floor-plans` | 21 MB |

### C. 历史报告截图（381 MB 中的一部分）

报告正文是小文件，体积几乎全在截图。较早轮次的报告，其结论已被后续报告取代，可考虑只保留正文与结论、移除大图，或整体移出 `docs/`。**需要你划定哪些可以移出。**

| 报告 | 体积 | 轮次状态 |
| --- | ---: | --- |
| `release-review-20261204` | 56 MB | 当前候选的验收依据，**建议保留** |
| `audit-20261202` | 45 MB | AUD-09—13 已全部闭环或改善 |
| `atmosphere` | 30 MB | 12-01 曝光与晨昏天空 |
| `daylight-strength` | 24 MB | 11-26 白天天光 |
| `c-redesign-debug` | 23 MB | 12-03 修订，较新 |
| `pillow-fix` | 21 MB | 11-26 枕头黑斑，已修复 |
| `brightness` | 18 MB | 11-26 亮度试验，结论已被自适应曝光取代 |
| `audit-20261201` | 18 MB | 已被 12-02 审计接续 |
| `exposure-overlap` | 17 MB | 11-26 过曝与穿插，已修复 |
| `audit3-20261126` | 12 MB | 11-26 第三轮 |

### D. 宣传素材多版本（51 MB）

`docs/promo/` 同时存在 v2/v3/v4 六宫格与 20s/30s/60s 多版视频。正式站当前只用 `app-features-six-grid-v4.png` 与 `mobile-feature-tour-60s-v6.mp4`。可只保留正式版 + 最新草稿各一份。

### E. 长期措施

- PNG / PDF 目前未走 Git LFS（`.gitattributes` 只做了行尾规范）。继续加图册前建议设单文件体积门槛。
- 已有选择性 PNG 无损重压缩流程（`context/RESOURCE_STANDARD.md`），可对历史报告截图跑一遍。
- 注意：从当前提交删除文件只减少工作区体积，`.git/` 的 3.6 GB 不会下降，除非重写历史——那会使所有已记录的 SHA 失效，不建议。

## 执行前须确认

1. C、D 两类涉及已公开的报告与素材链接，删除后 `main` 预览站的历史链接会 404。需要确认是否接受，或改为保留正文、只删大图。
2. B 类需要先验证 Pages 装配能生成图册，否则正式站图册入口会失效。
3. A 类可以独立执行，不影响任何已发布链接。
