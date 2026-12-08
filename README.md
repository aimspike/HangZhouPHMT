# HangZhouPHMT · 项目说明与制作规范

璞荟铭庭 89-A / 89-B / 65-C 户型的平面图复原与三维浏览项目，运行时使用 WebGL1、离线烘焙照明与分房间场景反射。本文件用于项目说明与维护；面向看房用户的介绍在[仓库展示首页](.github/README.md)。

**[正式在线体验](https://aimspike.github.io/HangZhouPHMT/)** · [main 开发测试版](https://aimspike.github.io/HangZhouPHMT/preview/main/) · [验证与效果报告索引](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/) · [完整变更记录](CHANGELOG.md)

**[main综合图册 · CAD修正版](https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/)**：六户型、四整层、门窗定位已按[标准层CAD](https://aimspike.github.io/HangZhouPHMT/preview/main/library/standard-floor-cad-20261207/)修正；原线位与功能配色保留，原图楼号/最终门牌和窗改版次分列。本轮二维图册未替换三维或正式release。[本地资料与来源](references/phmt/standard-floor-cad-20261207/README.md)。

## 当前状态

| 项 | 当前值 |
| --- | --- |
| 正式站 (`release`) | 本次发布包 v1.2（2026-12-08），三户型及最新看房素材；[发布记录](context/RELEASE_V1_2.md) |
| 开发分支 (`main`) | 保留独立测试链接，当前发布包包含已验证的65C与手机检测修订 |
| 最新发布前校验 | [2026-12-08当前候选52ba4a7校验](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-review-20261208/)；未确认新增P0/P1，保留素材、空间/容量及真机条件 |
| 户型 | 89-A 边套、89-B 中间套、65-C 中间套，各含东西镜像 |
| 资源形态 | 轻量 HTML + 同站内容 hash 资源按需加载，无 CDN 与第三方运行依赖 |
| 保存与账号同步 | 暂停（待办 T06），已有本地设置只读恢复 |
| 待验收 | 真机与真机微信、持续帧率/发热；65C 次卧采用窄柜改善通行，床南约 0.55m 与柜容量取舍仍保留（AUD-12）；楼号 2/3/4 与门牌配准 |

最近三轮改动（完整记录见 [CHANGELOG.md](CHANGELOG.md)）：

- **2026-12-07**：65C次卧采用西北角窄柜改善柜前通行，保留0.55m床侧及储物取舍；新增持续采样入口与手机模拟验收。[方案与边界](context/AUD12_CLOSEOUT_20261207.md)
- **2026-12-04**：发布前审核完成，固定候选 `44158a6`；576 请求组合、388 稳定画布复核，无新增 P0/P1。[审核报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-review-20261204/)
- **2026-12-03**：离线光照配方 v2（4096 采样、AO 1024、6 次漫反射）；三户型门铰链与花洒/镜柜支撑修复；三维全天常亮。[光照对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/lighting-quality/)


现已接入三类户型及东西镜像：**89A 边套、89B 中间套、65C 中间套**，通过设置中的“户型”和朝向切换。

- [89A 东边套](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a&side=east)
- [89B 中间套](https://aimspike.github.io/HangZhouPHMT/preview/main/apartments/b/?decor=a)
- [65C 中间套](https://aimspike.github.io/HangZhouPHMT/preview/main/apartments/c/?decor=a)
- [新增户型实际 WebGL 画面与依据](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/apartments/)

B/C 分别按 W01 第9/10页及复审数据校准，独立墙线、门窗、家具、碰撞和烘焙；2025卧室改窗保留900mm内衬墙，不采用未来封窗。每套入口是轻量 HTML，共用同站按内容 hash 拆分的资源，按当前户型 / 设备 LOD / 装修 / 时段请求；切换会打开对应文档。图面未标注线位/节点为估算，楼内定位为示意，门牌尚未核实；西A默认1栋1801保持。

## 文档分工与任务入口

| 文档 | 用途 |
| --- | --- |
| [.github/README.md](.github/README.md) | GitHub 仓库首页：宣传介绍、在线体验、六宫格、视频链接与赞赏支持 |
| [README.md](README.md) | 项目说明、制作规范、构建与维护入口 |
| [AGENTS.md](AGENTS.md) | 在本项目中工作的**现行**约束与操作要求 |
| [CHANGELOG.md](CHANGELOG.md) | 按时间倒序的变更记录（原 README 顶部的日期新闻） |
| [context/archive/](context/archive/) | 历史决议与旧实现日志的归档，仅供追溯 |
| [context/CLEANUP_INVENTORY.md](context/CLEANUP_INVENTORY.md) | 仓库体积测量与待划定的清理清单 |
| [context/HANDOFF.md](context/HANDOFF.md) | 当前实现、历史决策、验证结果与续接上下文 |
| [context/REQUIREMENTS.md](context/REQUIREMENTS.md) | 用户需求及后续修订 |
| [context/TODO.md](context/TODO.md) | 后续目标 T01—T07 的状态、子任务、依赖与验收标准 |
| [context/DEPLOYMENT.md](context/DEPLOYMENT.md#分支与发布流程) | main / release 发布流程与部署记录 |
| [context/DEVELOPMENT.md](context/DEVELOPMENT.md#recent-changes) | 开发日志：近期效果提升、功能开发、验证与发布清单，以及历史开发说明 |

GitHub 优先展示所浏览分支的 `.github/README.md`；仓库根首页采用默认分支 `release`。v1.2发布包采用最新三户型引导和12-08第三版看房素材，展示链接指向正式根站；main测试链接独立保留。实际发布结果以[发布记录](context/RELEASE_V1_2.md)及各入口deployment.json为准。本文件供项目维护使用。开始任务前先阅读 `AGENTS.md`、`context/HANDOFF.md`、`context/REQUIREMENTS.md` 和本文件；历史说明以当前指引为准。

## 工程结构

| 路径 | 职责 |
| --- | --- |
| [src/house.template.html](src/house.template.html) | 主模板、场景、交互、界面与诊断接口 |
| [src/interior.js](src/interior.js) | 分房间材质、7 扇房门、碰撞与透明楼栋 |
| [src/environment.js](src/environment.js) | 天空、城市、小区示意及楼层高度适配 |
| [src/site-context.js](src/site-context.js) | 小区楼体、街道、园林及周边建筑的批量建模 |
| [src/site-environment.json](src/site-environment.json) | 环境布局、资料来源、定位与精度边界 |
| [src/asset-rebuild.js](src/asset-rebuild.js) | Blender 双 LOD 模型与内嵌 PBR 资源加载 |
| [src/decor-preset-a.js](src/decor-preset-a.js) | 独立可选家装 A 家具层 |
| [src/render-quality.js](src/render-quality.js) | 画质档位、分房间反射及接触遮蔽 |
| [src/settings-storage.js](src/settings-storage.js) | 保存/同步原型及暂停期的既有设置只读恢复 |
| [src/plan-layout.json](src/plan-layout.json) | 图纸与网页共用的墙线、门洞、门配置及原图实黑标记 |
| [src/building-profile.json](src/building-profile.json) | 四幢地上24层、官方来源与默认 / 历史楼层边界 |
| [src/wall_junctions.py](src/wall_junctions.py) | 网页与矢量图共用的 11 处直角补片 |
| [src/roof_geometry.py](src/roof_geometry.py) | 从网页导出的屋顶轮廓生成烘焙遮挡体与贴图范围，含阳台顶板 |
| [src/bake-source.json](src/bake-source.json) | 建筑烘焙几何快照，当前 134 mesh、屋顶 id 131；89A 入口加载 219 张回退纹理（`assets/static-bake/` 目录现有 236 张，差额为未进入当前入口清单的图） |
| [src/build_house.py](src/build_house.py) | 校验模型/烘焙，生成轻量入口和按需hash资源；可额外导出单HTML |
| [docs/index.html](docs/index.html) | Pages轻量入口，资源由同站runtime按需提供 |
| [plans/](plans/) | 复原 SVG / PDF / PNG 平面图 |
| [references/](references/) | 原始图纸、装修参考与可追溯小区资料 |
| [assets/](assets/) | 处理后的公开图片、实际场景截图与宣传成品 |
| [validation/](validation/) | 验证脚本、结果与实际画布截图 |
| [scripts/assemble_pages.py](scripts/assemble_pages.py) | 组合正式站点与 main 独立测试站点 |
| `work/` | 中间文件、采集脚本与临时工具，Git 忽略 |
| `.local/` | 完整本地会话备份，Git 忽略，不发布 |

以当前工作区及 `git rev-parse --show-toplevel` 确认项目目录；当前克隆为 `C:/PHMT`，远程为 `aimspike/HangZhouPHMT`。

## 本地构建与预览

Python 3.10+ 与 Pillow 用于构建及PNG数值无损比较（仅开发依赖，不进入网页）：

```sh
python src/build_house.py
python -m http.server 8879 --bind 127.0.0.1
```

从项目根目录提供服务，访问 [本地网页](http://127.0.0.1:8879/docs/)。也可以直接在支持 WebGL 的浏览器中打开 `docs/index.html`。

重新绘图或烘焙时安装所需依赖：

```sh
python -m pip install -r requirements.txt
```

平面图默认使用 Windows 微软雅黑；其他系统通过 `HOUSE_FONT` 指定支持中文的 TTF / TTC 文件。浏览器检查使用 Node.js、Playwright 与 Chrome；`PLAYWRIGHT_MODULE` 指向本机 Playwright 包，`CHROME_PATH` 可指定浏览器路径。

修改应用源码后重新构建并同步提交 `docs/index.html`，不要只编辑生成文件。文档或已有宣传素材的整理不需要重新构建应用。

V16 的重建资产与可编辑 Blender 主文件在 [assets/rebuild/](assets/rebuild/README.md)。材质生成先运行 `python scripts/prepare_rebuild_materials.py`，模型使用 Blender 5.3 执行 `scripts/rebuild_scene_assets.py`，最后构建。生成文件已提交，日常 HTML 构建无需安装 Blender；构建会校验生成脚本哈希，拒绝过期导出资源。

## 制作规范

### 图纸、模型与家具

- 所有墙体保持横平竖直；照片斜线来自纸面褶皱。墙线、门洞、门配置和实黑标记统一维护在 `src/plan-layout.json`，修改门洞须同步重绘与重烘焙。
- 承重标记仅按原图实黑区域转录，不按墙厚自动推断。楼栋轮廓取自示意图，当前户型位于左端；其他户型、总层数、周边环境及估算尺寸不能描述为测绘结果或施工依据。
- 阳台东西侧均为全高实墙；西侧与邻居相连，不能按低围栏剖切。家具布置不得通过移动原墙或门洞解决。
- 装修只保留毛坯与 A。毛坯无家具、采用水泥基底；A 的电视在客厅北侧、沙发在南侧，主卧床头朝西贴墙、次卧朝东贴墙，衣柜背面贴墙，保留书房推拉门停车空间与卧室门扫掠、床三侧通道。
- 7 扇入户和房间门默认平开。两卧室仅允许贴墙平开；书房、厨房、卫生间、储藏间可选房外单侧吊轨推拉，保留用户已保存的门型与状态。

### 渲染、适配与保存

- 在线应用是同站自托管的轻量 HTML 加按内容 hash 按需加载的资源，无 CDN 与第三方运行时依赖；`--standalone` 只用于导出离线单文件，不作为站点入口。保留微信与移动布局、默认收起的设置面板、canvas 显式视口尺寸和 WebGL1 兼容。
- 材质 clone 保留 `onBeforeCompile`、`customProgramCacheKey` 与光照 `uv2`。天光占用灯光贴图 R 通道，G/B 保留夜间灯具；太阳反射和天光采用 sqrt 编码，在 shader 中解码后参与线性照明。
- 分房间反射相机 far 须覆盖半径 420m 的天空。透明混合不写 RGBE 目标，优先 linear half-float，缺扩展回退 linear RGBA8；环境反射与烘焙漫反射避免重复累加。
- 当前默认夜晚，已有个人设置优先。画质 auto / high / balanced / light 可切换，既有保存值只读恢复，新修改暂不保存；桌面 auto 精细、触屏与微信 auto 均衡，移动设备使用兼容烘焙阴影。运行时路径追踪已移除。
- 保存与同步暂停期间不发云请求；已有本地记录保持。`cloud-config.json` 为空时也不得发云请求。可选 Supabase 部署见 [cloud/README.md](cloud/README.md)；令牌不得导出，凭据不得写入源码、日志或仓库。

### 图文与视频素材

- 用户原图保留原始内容、分类与来源；装修参考在 [references/interior/preset-a/](references/interior/preset-a/README.md)，实际网页场景图在 [assets/interior/preset-a/](assets/interior/preset-a/README.md)。
- 最新宣传成品、分镜、规格和验证放在 [assets/promo/main-20261208/](assets/promo/main-20261208/README.md)，网页下载副本在 [docs/promo/](docs/promo/)，[素材预览](https://aimspike.github.io/HangZhouPHMT/preview/main/promo/?v=3)。第三版60秒柔和中文配音视频使用多机位逛客厅/厨房/卧室/卫浴/书房，室内画面1.35倍节奏、声音原速，保留10秒毛坯三机位；删除天光宣传项，六宫格同步，二维码指向正式网址。11-26旧素材保留为历史版，前两版12-08素材可按Git历史追溯，正式入口随release保持。
- 截图和视频须来自实际页面；说明采集视口、浏览器与后期排版范围。手机视口录制或微信 UA 模拟不能称为物理手机录屏、真机微信验证或照片级效果。
- 原始录屏、排版与音频中间文件写入 `work/`；`.local/` 不提交、不发布。首页链接须适配 `.github/README.md` 所在目录，新素材尚在 main 时使用明确的预览链接。

## 几何变更与重烘焙

修改建筑几何或门洞后，先在浏览器通过 `houseBakeSource()` 导出并更新 `src/bake-source.json`；同步图纸时运行：

```sh
python src/redraw_plan.py
```

再按顺序完成全量烘焙与构建：

```sh
python src/bake_lighting.py
python src/bake_sun.py
python src/build_house.py
```

`bake_sun.py` 依次调用 `solar_bake.py` 和 `sky_bake.py`。改变太阳参考日期或朝向时先更新并运行 `src/make_solar.py`。仅家具、表面材质或纯渲染变化无需重烘焙建筑，但应验证 `houseBakeSource()` 与既有快照一致。

## 验证与交付

按变更范围选择检查，结果和截图放入 `validation/`：

| 变更范围 | 对应验证 |
| --- | --- |
| 页面与渲染 | 桌面和移动横竖屏启动、各户型回退纹理全部加载（89A 为 219 张）、屋顶覆盖、控制交互，无脚本 / shader 错误或自动外部请求 |
| 家具与门 | `node validation/verify-decor-preset.cjs`；家具门扫掠、贴墙、床三侧通行与安全观景点；改门位置额外检查 `houseViewer.doorMotion()` 和 `doorClosure()` |
| 渲染品质 | `node validation/verify-render-quality.cjs`；昼夜、画质保存、HDR / depth 缺失回退；手机阴影检查见 [本机验证说明](context/MOBILE_VERIFICATION.md) |
| 发布装配 | `python -m unittest discover -s validation -p test_pages_assembly.py -v` |
| 文档与宣传 | 相对链接、图片和视频可打开；桌面 / 移动排版、媒体规格、字幕及播放；说明模拟与实机范围 |

运行浏览器脚本前按上文在项目根目录启动 8879 服务，并配置本机 Playwright。测试通过后检查 diff，提交与推送 Git，并检查对应公开测试内容；保存验证证据。后续目标推进时同步更新 [TodoList](context/TODO.md)。

## 分支与发布

开发前按 [git-sync-before-feature 工作要求](AGENTS.md) 检查状态、分支与 upstream；工作区干净且目标正确时先执行 `git pull --ff-only`。遇到本地改动、分叉或同步失败先保留现场并解决，不自动 stash、rebase、丢弃改动或强推。

- `main` 是开发分支，也是仓库展示首页的维护分支。验证后提交并 `git push origin main`，更新 [main 测试版](https://aimspike.github.io/HangZhouPHMT/preview/main/)。
- `release` 是正式发布分支。[正式网址](https://aimspike.github.io/HangZhouPHMT/)始终使用 `release/docs`；仅在用户要求正式发布时，将已验证 main 快进合入 release。
- GitHub Actions 分别检出两分支，由 `scripts/assemble_pages.py` 组合发布。main 测试页有独立标题、noindex 和设置命名空间；每个入口的 `deployment.json` 记录分支和提交。

完整步骤与发布证据见 [context/DEPLOYMENT.md](context/DEPLOYMENT.md#分支与发布流程)。仅调整仓库 Markdown 不改变正式应用版本。

## 资料与边界

**新增：[全户型与窗改整理](references/phmt/floor-plans/README.md) · [在线图册（main）](https://aimspike.github.io/HangZhouPHMT/preview/main/library/floor-plans/) · [8页PDF](references/phmt/floor-plans/floor-plans.pdf)**。A/B/C统一命名，三类户型各有原窗、2025外窗公示和两轮综合标注版，并提供左右镜像、18张SVG/PNG及原图定位。2025的65-A与2026的C为同一65㎡户型族；所有扩窗保留900mm内衬墙。2026封窗样式A选4、B/C选2，最终封闭范围及A立面高度冲突仍待确认。

资料已完成[隐私复核与处理](context/PRIVACY_REVIEW.md)：早期合同性质原照移出公开库，G01/G04及其预览、资料册和ZIP提供脱敏版；赞赏付款码保留。

新增：[客厅落地窗变更专题](references/phmt/window-change-2025/README.md) · [在线图文目录](https://aimspike.github.io/HangZhouPHMT/preview/main/library/window-change-2025/)。已取得2025年8月25日公示转载、15页优化方案与配套资料，方案第8页记载89㎡边套客厅900mm窗台窗改落地窗，内侧仍设置900mm高内衬墙；45页专题册及独立ZIP已入库。2026年阳台/设备平台封窗独立标注，尚缺规划批复及最终竣工节点。

**[项目资料总目录](references/README.md)** · [建筑与户型资料册：19份资料](references/phmt/drawings/README.md) · [在线图文目录（main）](https://aimspike.github.io/HangZhouPHMT/preview/main/library/phmt-drawings/) · [24页合订PDF](references/phmt/drawings/catalog-redacted.pdf)

2026-11-30已将此前收集的19份资料全部入库，包含官方竣工总平与配套文件、A/B/C三种销售户型、早期规划、楼栋户型分布、沙盘与施工照片、西侧公租房对照。G01/G04提供脱敏副本，其余原件、水印、编号、采集日期与来源保留；完整施工图/CAD和开发商首发楼书线索单独列出。

[小区公开资料与来源](references/phmt/README.md) · [图纸复核记录](context/PLAN_AUDIT.md) · [光照方案评估](context/LIGHTING_OPTIONS.md) · [第三方授权](licenses/THIRD_PARTY.md)

照片复原与程序化环境用于浏览、讨论及方案示意；尺寸和结构性质以正式图纸为准。自动化浏览器、WebKit 和微信 UA 检查与真实手机检查分开记录，未经实机验证不得补记真机通过。

## v1.1 展示素材重录与正式发布（2026-11-26）

用户明确要求重录视频、重拍六宫格并发布到release。应用保持V16.2，新片60秒/1080×1920/30fps，六宫格1800×2400，配音末章已纠正为本次浏览生效。[正式视频与图片](https://aimspike.github.io/HangZhouPHMT/promo/) · [素材与验证](assets/promo/mobile-v16.2-20261126/README.md) · [发布说明](context/RELEASE_V1_1.md)。VIS-04/05作为已知问题保留，本轮不自动修复。
