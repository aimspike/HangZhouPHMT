# 项目工作指引

本文件是**现行**的硬性约束。带日期的历史决议原文保存在 [context/archive/AGENTS_DECISIONS.md](context/archive/AGENTS_DECISIONS.md)，供追溯取舍与边界；两者冲突时以本文件为准。

开始任何修改前，先阅读 `context/HANDOFF.md`、`context/REQUIREMENTS.md` 和 `README.md`。

## 开始修改前

- 每次开始新功能、修复或其他代码修改前，先使用 `$git-sync-before-feature` Skill 检查工作区，并在工作区干净、分支及 upstream 正确时执行 `git pull --ff-only`；同步成功后再修改文件。同一任务内连续编辑无需重复拉取。若 Skill 尚不可用，也必须遵循此规则；本地有改动、分支分叉或同步失败时保留现场，说明阻碍并先解决同步问题，不自动 stash、rebase、丢弃改动或强推。
- 项目目录以用户当前指定的工作区和 `git rev-parse --show-toplevel` 为准；当前克隆为 `C:/PHMT`，历史记录中的 `D:/HangZhouPHMT` 不应覆盖当前工作区。GitHub 为 `aimspike/HangZhouPHMT`，展示地址 `https://aimspike.github.io/HangZhouPHMT/`。
- 中间文件写入 `work/`。无需创建新会话或子代理。
- `.local/` 是完整本地会话备份，不得提交 Git 或发布到网站。凭据不可写入源码、日志或仓库。

## 构建与分支

- `src/house.template.html` 为主模板，`src/interior.js` 管理分房间材质与门，`src/environment.js` 管理室外环境。编辑源码后重新构建，**不要只改生成的 HTML**。
- `python src/build_house.py` 生成 `docs/index.html` 与同站按需 hash 资源，在线版无 CDN / 站外运行请求；`--standalone` 额外导出 work 中的离线单 HTML，不作为站点入口。传输与画面依照 `context/RESOURCE_STANDARD.md` 验证。
- 资源制作遵循 `context/RESOURCE_STANDARD.md`：显式版本、家具索引差分、选择性 PNG 像素无损重压缩、模型原字节传输、兼容光照按通道合包，相同公共代码跨户型同 URL。该标准覆盖历史的"单 HTML 自包含"要求。
- 每次修改完成后进行对应验证，提交 Git 并推送。`main` 为开发分支，展示页变更需同步更新 `docs/` 并检查 `https://aimspike.github.io/HangZhouPHMT/preview/main/`；`release` 为正式发布分支，正式网址始终使用它的 `docs/`。常规开发只推送 `main`，用户要求正式发布时才将已验证的 `main` 合入 `release`。发布流程见 `context/DEPLOYMENT.md`。
- 报告索引由 `scripts/build_report_index.py` 扫描 `docs/quality-report/` 生成，新增报告后重新运行。

## 几何、墙线与图纸

- 所有墙体必须横平竖直；照片中的斜线是纸面褶皱。
- `src/plan-layout.json` 是网页及其模型派生图的墙线、门洞、门配置和原图实黑标记共同来源；修改网页门洞必须同步重绘和重烘焙。2026-12-08用户指定综合图册改采CAD-01：该册二维户型/标准层以标准层CAD原线位为依据，和现有三维模型分别记录版次；不以二维入册自动修改三维或烘焙。
- 承重标记仅根据原图实黑区域，**不可自动把厚墙全部标为承重**，也不得据此认定可拆。
- `wall_junctions.py` 为网页与矢量图共享的 11 处直角补片。
- 楼栋轮廓来自示意图；其他户型、总层数、楼内位置与门牌不应描述为测绘结果。楼号 1 号东北靠诚业南路由用户确认，2/3/4 为销售鸟瞰配准暂定。
- 层高固定为 3.00m 项目模型值，净高 2.80m 须另列，不混称层高。楼栋总层数由 `building-profile.json` 逐栋固定，不恢复总层数 / 层高控件。
- 图册制图遵循 `context/DRAWING_STANDARD.md`；禁止用通用重复窗格冒充各栋立面。

## 烘焙与光照

- 修改几何或门洞后，通过浏览器 `houseBakeSource()` 导出 `src/bake-source.json`，再依次运行 `bake_lighting.py`、`bake_sun.py`、`build_house.py`。纯渲染 / UI 改动不需要重烘焙。
- 高质量照明按 `scripts/lighting-quality-profile.json` 与 `bake_quality_lighting.py` 的 v2 配方：建筑 / 家具 4096、AO 1024、6 次漫反射、独立 chart 的 OIDN RTLightmap，无额外高斯平滑；电脑 1536 / 手机 1024 图集与 16 位反射。不得提高曝光范围来代替光照细节。
- 日光与天光各自有增益控件。`bake_sun.py` 依次调用 `solar_bake.py` 和 `sky_bake.py`；天空占用灯光贴图 R 通道，G/B 是夜间灯具，必须保持。太阳反射和天光用 sqrt 编码，shader 解码后参与线性照明。
- 固定烘焙按单面排图、4px gutter 及 texel 中心 UV，保留原 uv2 供回退；修改映射需同步离线 / 运行时并检查 `verify-lightmap-charts.py`。
- 门态 / 材质 / 顶面失配时走兼容照明：保留当前装修的 Cycles 天光 / 灯光间接基底，太阳用当前门段遮挡、反射从当前场景生成；不得恢复全黑占位贴图。这是近似传输，**不宣称任意改门 / 材质后全量重烘焙**。
- 运行时路径追踪已移除，未获新要求时不恢复；替代方案见 `context/LIGHTING_OPTIONS.md`。

## 渲染与适配

- 保留微信和手机适配，设置面板默认收起、canvas 显式视口尺寸及 WebGL1 兼容。
- 保留材质 clone 的 `onBeforeCompile` / `customProgramCacheKey`，及光照 uv2。
- `src/render-quality.js` 提供分房间场景反射 / PMREM 与深度接触遮蔽。天空半径 420m，反射相机 far 必须覆盖天空；透明混合不能写 RGBE 目标，优先 linear half-float，缺扩展回退 linear RGBA8。烘焙漫反射与环境反射避免重复累加。
- 画质 auto / high / balanced / light 纳入现有设置保存；桌面 auto 精细、触屏 / 微信 auto 均衡。
- 曝光为自适应：`src/auto-exposure.js` 按实际画面中间调平滑测光，等烘焙 / 反射稳定后参与。**不得在灯开关、房间切换、三维 / 室内互切或鼠标松开事件中跳设曝光**；二维图仍固定曝光。
- `src/surface-ownership.js` 仅在绘制期间裁除可见建筑同向轴对齐共面覆盖，保留 uv2 / houseStaticUV，finally 恢复源几何；不改建筑 bake-source。
- 环境外壳预算 120k 三角形 / 200 对象覆盖 A/B/C。B/C 楼栋外壳由 `building_envelope.py` 从同一米制 plan 生成，勿恢复通用楼体中心或重复窗贴图。

## 界面与交互

- 设置面板首区是房间选择，按当前 rooms（除 equipment）生成，包含玄关 / 过道；点击后相机须落在该房间内可通行处。
- 房屋选择提供楼号 / 住宅楼层 / 户号，同排三列，默认 1-1801，数据源 `src/residence-catalogue.json`。
- **不得恢复**"楼层与透明楼栋"控件、透明结构线框、总层数 / 层高设置。
- 灯状态独立放在三维与室内主界面，设置面板仅保留亮度。三维（普通 / 整栋 / 小区）室内灯全天强制开且禁用开关；室内白天默认关灯、允许手动开关，夜晚强制常亮并显示"常亮"。切换房间 / 浏览模式不重置手动状态；旧记录只读恢复。
- 手机横屏：楼栋 / 小区入口横排置于缩放工具上方，与底部工具栏至少间隔 8px；各控件保留 44px 触控高度，避开 safe-area 与左下方向键。
- `showFurniture` 仅控制家具显隐，固定照明 / AO / 反射按 `decorPreset` 选择；隐藏家装 A 不能切到毛坯烘焙。
- 模型调试在设置内，诊断不进曝光 / 反射，退出后恢复正常材质与平滑曝光。

## 门与家具

- 7 扇入户 / 房间门全部默认平开。两间卧室门仅允许贴墙平开；书房、厨房、卫生间、储藏间可选房外单侧吊轨推拉。保留用户已有保存设置。
- 平开门保留原门洞、门扇轨迹及贴墙停车，通过三组等长双臂偏心铰链连接门框和门扇；硬件需与门扇一起做 25 步墙 / 其他门框及每门对 625 态检查，不能只验门体。
- 改门位置需运行 `houseViewer.doorMotion()` 和 `doorClosure()` 检查墙、门扇与门框。
- 装修方案仅有毛坯（无家具、水泥基底）和 A。按2026-12-08最新要求，无显式`decor`时A/B/C统一默认家装A与三维；旧毛坯选择不覆盖入口默认，`decor=a/bare`和明确`mode`链接仍优先，旧记录保留且只读。
- `src/decor-preset-a.js` 是独立可选家装层。仅调整此层家具不改变建筑烘焙快照，但应验证 `houseBakeSource()` 一致、`decorDoorClearance()` 无碰撞及观景位置可移动；建筑墙线 / 门洞更改仍须全量重烘焙。
- 床头必须贴实墙，且不能与卧室门打开后停靠的墙面同侧；衣柜背面与床头应贴墙，床其余三边通行必须验证。89A 主卧西、次卧东；89B 主卧东、次卧西；65C 主次卧均西；东西镜像整体翻转。
- 花洒须有实墙支座，镜柜 / 电视须有连续支撑，不得装在玻璃上，也不得为此新增建筑墙。
- 不得通过移动原墙 / 门来容纳家具。

## 户型与镜像

- A 东西镜像按 root x 翻转，世界太阳不翻转。
- B/C 独立数据在 `src/apartments/{b,c}`，家具在 `apartment-decor.js`；`build_house.py` 同时生成 `docs/apartments/b`、`c`，**不能用 A 缩放冒充**。
- B/C 用 `export_apartment_sources.cjs` 导建筑、`export_static_bake_scene.cjs` 的 STATIC_OUTPUT 隔离导全场景，`bake_apartment_lighting.py` 依次灯 / 太阳 / 天光及镜像太阳，`bake_apartment_cycles.py` 按 APARTMENT_FAMILY 及 APARTMENT_EAST 生成独立包。
- B/C 保留原方案 900mm 内衬墙；生活阳台与南北设备平台暂不封窗，不采用 2026 未来封窗选项。阳台东西两侧均为全高实墙。

## 保存与隐私

- `settings-storage.js` 为本地 / 可选 Supabase 云同步；配置为空不得发云请求。公开配置在 `cloud-config.json`，部署 SQL / 说明在 `cloud/`。会话令牌不得导出或提交。
- **"保存与账号同步"当前暂停**（待办 T06）：`enabled:false` 停止写入、导入导出、登录 / 云请求和后台同步；已有本地设置只读恢复、数据不删。未获重新实施要求前不要自动恢复；涉及保存的历史验证须按暂停状态判断。

## 验证与表述

- 用桌面和移动视口验证启动、全部烘焙纹理加载、屋顶覆盖与控制交互。
- 截图须来自真实 WebGL 画布；**模拟微信不代表真机微信已验证**，不能称照片级或真机验收。
- 预算通过不能代称真机帧率 / 发热已验。
- 报告中区分本轮新增检查与沿用的历史证据，不把不同轮次的计数相加。
