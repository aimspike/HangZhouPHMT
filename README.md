# HangZhouPHMT · 项目说明与制作规范

**2026-12-04发布前审核完成：[当前候选审核、388张图册及新展示草稿](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-review-20261204/)**。应用候选44158a6，已等待其他相关会话完成并复核；本轮覆盖内未确认新增P0/P1。AUD-12的65C柜前约0.38m限制与真机验收保留，高清数据代价如实列明；新36秒无声短片和六宫格仍为准备草稿，正式release未更新。[审核记录](context/RELEASE_REVIEW_2026-12-04.md) · [下一版本说明草案](context/RELEASE_NOTES_DRAFT_2026-12-04.md)。下方旧日期说明是历史记录，当前灯控、布局和问题状态以上方最新修订及TodoList为准。

2026-12-03：提升离线光照质量：建筑/家具4096采样、AO1024、6次漫反射，采用光照图专用降噪；电脑1536/手机1024图集和两档16位反射按需加载。[固定/自动曝光画面对比及实际下载数据](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/lighting-quality/) · [配方、压缩和验证方法](context/LIGHTING_QUALITY_20261203.md)。

2026-12-03：修复89B卧室门与门框脱开的观感，三类户型平开门补齐可随开合连接的偏心铰链。B/C花洒安装在实墙，补齐带编号的同源部件变换；阳台镜柜增加落地柜背架，电视补柜面支座。[门与安装件复核报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/fixture-door-mounting/) · [范围和检查方法](context/FIXTURE_DOORS_20261203.md)。

2026-12-03：三维模式全天强制开灯，普通俯瞰/整栋/小区均显示常亮；室内白天仍可手动。切时段的曝光过渡缩短，保持连续适应。[实际画面对比与过渡曲线](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/orbit-daylight/)。

2026-12-03：修复地坪、墙角、窗框的重复可见面及厨房吊轨接缝，新增“设置→模型调试”的归属/线框/法线/深度视图。65C次卧床改1.20米、客厅朝向与卫生间重排、玄关厨房入口改双片收叠门；原图实黑结构待核标记同步网页/图册。[实际画面与检查报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/c-redesign-debug/) · [修订和保留限制](context/C_REDESIGN_DEBUG_20261203.md)。

2026-12-03 AUD-11夜景：小区道路与楼体加入室外专用天空散射及柔和暖光池，保留夜晚色调，复查总览/室内曝光平滑过渡；不改室内烘焙和曝光范围。[实际稳定画面对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/community-night/) · [修复记录](context/COMMUNITY_NIGHT_20261203.md)。

2026-12-03：首次打开默认显示家装A，明确毛坯链接及有效旧设置仍按原选择。65C沙发移到卧室侧实墙，腾出玄关与客厅通道；89B补回主卧与设备平台之间的实墙，图纸/照明同步。[本轮修复记录](context/SOFA_WALL_DEFAULT_20261203.md) · [实际前后画面与报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/sofa-wall-20261203/)。

2026-12-03图册复核：重新对照原总平修订S01—S03，补低层配套、楼外梯、停车、坡道及消防场地；平面墙接点闭合，四向门窗增加平面索引与编号。[查看当前图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/) · [复核说明](context/ATLAS_REVISION_20261203.md)。

2026-12-02 P1修复：改门、隐藏顶面或调整墙材后，兼容照明保留可用的天空/灯光间接传输，修正分房间材质仍读取黑色占位贴图的问题；正常固定态画面保持。新增实际鼠标拖动/松手/键盘平移、逐房间及地面深度复核：[P1照明修复与移动镜头证据](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/p1-lighting-motion/)。任意门态/材质的间接反弹仍是近似，不代表浏览器内完整重烘焙；当前状态见[TodoList](context/TODO.md)。

**当前效果审计（2026-12-02）：[4项问题、复现与388张稳定画面](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/audit-20261202/) · [TodoList](context/TODO.md) · [完整记录](context/VISUAL_AUDIT_2026-12-02.md)**。main基线05ab15e；门态回退持续发黑、横屏按钮遮挡、小区夜景偏暗及65C次卧局部通道限制均保留待办。本轮只记录，不修应用、不发布release。

**图册制图已更新**：核对原附件后提取提升方案外观、入口及改窗图；平面重制为分层SVG，增加6份毫米CAD DXF，注释放图外。[查看当前图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/) · [制图说明](context/DRAWING_STANDARD.md)。

后续资源制作和发布统一遵循[网页资源标准](context/RESOURCE_STANDARD.md)：当前状态按需下载、hash缓存复用、显式版本编码、索引差分、选择性PNG无损压缩与兼容光照分包。每轮变更须量测实际传输，并核对原数值、相同机位画面、失败回退和公开部署。

[第二轮资源优化实测与标准](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/resource-optimization/)：在第一轮按需拆分基础上，继续减少首开字节和改门回退请求；原模型、光照和几何数据保持。CI发布前检查版本化资源格式、引用完整、量化数组/光照索引往返及公共代码跨户型复用。
**楼号核对修订：1号楼在东北侧、靠诚业南路（用户确认）；当前北排西2东1、南排西3东4，其余三栋为销售图配准暂定。** [原总平工程编号与最终楼号的问题记录](references/phmt/building-number-20261202/README.md)。

最新开发：房屋入口采用楼号、楼层、户号，默认1-1801；89B餐区移至厨房南墙双人卡座，玄关通道让出。户表/模型匹配与待核朝向边界见[依据说明](context/RESIDENCE_CATALOGUE.md)，[实际前后画面报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/residence-dining/)。


**当前平面与外立面图册：[所有户型、小区总平、各栋立面与合并做法](https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/)** · [资料分类目录](references/phmt/current-atlas-20261202/inventory.html)。21页、18张重绘图；正文只保留最终采用结果，原始出处以简短来源链接查阅。完整北立面与正式节点缺件在图上注明。

2026-12-02床头修订：89B主卧床头靠东墙、次卧靠西墙，65C两间床头均靠西侧实墙，避开卧室门打开后的停靠墙；床头柜同步移动，镜像整体翻转。[床头贴墙与开门方向复核](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/middle-decor/#headboards)。

**89B / 65C 家装 A 家具与门停靠调整（2026-12-02）：[实际前后比较、通路尺寸及验证报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/middle-decor/)**。89B 卡座餐区和床柜重新安排；65C 双人沙发、靠墙边几与紧凑餐区释放中央通路，次卧采用0.90米单人床。房间门贴侧墙、厨房门沿墙展开，入户门外开避让；完整开关扫掠与两镜像验证，照明/AO/反射同步重算。65C次卧南侧约0.485米局部受限，尺寸为模型值。

2026-12-02资源加载改为轻量网页与同站独立资源：按当前户型、设备画质档、装修、时段和房间反射下载，内容指纹缓存复用。该架构覆盖下文历史“单HTML”说明；运行不使用CDN。已访问内容可从浏览器资源缓存复用，未下载内容断网不可用；`python src/build_house.py --standalone`可另外导出work中的单文件，不作为站点入口。账号和设置保存继续暂停。

[下载量与缓存实测报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/resource-loading/) · [资源构建和缓存机制](context/RESOURCE_LOADING.md)。三套同机位/曝光实际画布与嵌入版本逐像素一致，模型/烘焙原资产保持；性能数字采用真实服务器发送字节，不等同固定秒数或真机体验。

2026-12-02界面调整：设置顶部直接选择当前户型的实际房间，包含玄关/过道；户型与朝向独立保留。已移除“楼层与透明楼栋”整组及透明结构显示，默认视景仍在18层，旧楼层/透明记录不再参与渲染。房间导航落在对应房间内可通行位置，保存账号继续暂停。

**B/C 中间套与整栋外表面对齐（2026-12-02）：[原图、配准示意与实际画面对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/middle-envelope/)**。89B / 65C 沿各自南侧轮廓定位，所选楼栋上下层外墙使用对应米制窗洞与阳台，整栋线框、邻户剖切和镜像同步；公共核心与具体楼号 / 门牌关系仍为示意。室内模型与全部烘焙资产保持，继续夜晚常亮和自适应曝光；只更新 main。

**启动与效果审计（2026-12-01）：[完整在线报告与逐房间图册](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/audit-20261201/) · [问题、修复及验证记录](context/VISUAL_AUDIT_2026-12-01.md)**。修复大文件下载/后台等待期间的启动误报，复查三类户型及镜像；纠正B/C家具正反面、柜背外露、椅子朝向、厨房五金和C厨房开向，重新生成对应照明/AO/反射。任意改门态后的兼容照明仍与默认固定烘焙有质感差别，真机微信尚未验收。

**当前图纸复审：[三户型图纸与建筑交付核对报告](references/phmt/plan-review-20261201/README.md)** · [在线报告](https://aimspike.github.io/HangZhouPHMT/preview/main/library/plan-review-20261201/) · [45页PDF](references/phmt/plan-review-20261201/plan-review.pdf)。含原始资料、审核平面及镜像、实黑结构待核图、四向外立面、改窗前后图和38项门窗/洞口清单。C餐厅北窗及左纵链2600/3100/3500/700以本次复审为准；承重性质与开发商交付规格待正式结构图、门窗表和合同确认。

璞荟铭庭 89-A / 89-B / 65-C 户型的平面图复原与三维浏览项目。支持西边套与东边套镜像，设置切换或用 `?side=east&decor=a` 打开东边套；世界太阳朝向保持，东侧日光与反射独立烘焙。`main` 当前候选为 `44158a6`，尚未定产品版本号（页面标题中的 V16 只指 2026-11 的资产重建轮次）；运行时使用 WebGL1、实时烘焙照明与分房间场景反射。

V16.1 家装 A 重建及接缝修复已合入 `main`，同时保留阳台顶板、顶灯和配套烘焙，后续在主干开发。[main 家装 A 测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a) · [PC / 手机效果报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/) · [重建与验收状态](context/ASSET_REBUILD.md)。工业级整体效果和真机微信仍待验收；正式站仍是 `release` 的 `640878b`（V1.1）。

**[仓库展示首页](.github/README.md)** · [正式在线体验](https://aimspike.github.io/HangZhouPHMT/) · [main 开发测试版](https://aimspike.github.io/HangZhouPHMT/preview/main/)

**此前全房间图册：[2025落地窗全房间重绘](references/phmt/room-plans-2025/README.md) · [在线图文目录](https://aimspike.github.io/HangZhouPHMT/preview/main/library/room-plans-2025/) · [38页PDF](references/phmt/room-plans-2025/room-plans.pdf)**。A/B/C三类整套及31个房间/开放空间，68组SVG/PNG含镜像。按本轮要求暂不采用设备平台和生活阳台封窗，A客厅按最新用户修订拆除窗下墙和内衬墙，B/C原资料表达保持；外侧尺寸链转录原图，室内线位为近似描图，非实测净尺寸或施工图。

主干最新细节修正：[入户门框、米白冰箱、厨房油烟机与窗帘前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/room-refinements.html)。包含桌面/手机视口的昼夜实际网页截图，建筑墙线、原始门洞与阳台烘焙保持。

89A客厅外窗按用户指定专题册第12页（W01第8页）的“调整后立面”修正为**一块宽幅通高玻璃＋一列窄窗上下分格**；已纠正上一版三等分及整宽横档。当前西边套为原图镜像，外侧正视左窄右宽，900mm处横框仅在北端窄列，宽玻璃没有中间框；按用户最新要求拆除客厅900mm窗下墙、内衬墙及木窗台，室内下部可透过玻璃看到室外。生活阳台、南北设备平台暂不封窗，原洞口位置/宽度和其他门窗/墙线保持。[原始立面、镜像对应及实际前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/window-89a.html) · [复原平面图](plans/restored-floor-plan.svg)。窗顶按指定立面三层比例校准为约2.20m，下框与地板齐平，地板补至框内侧。层高固定3.00m、室内净高2.80m是项目模型值；现有资料未直接标标准层高。约2:1宽窄比例和未标节点仍是估算，非竣工节点；几何与照明/AO/反射同步重生成。

最新调整：[家具接缝、阳台洗烘洗漱角与窗玻璃反射对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/compact.html)。包含18类双档模型装配检查、贴墙/落地与昼夜实际网页画布。

新增：[Cycles固定光照 / AO / 反射前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/static-lighting.html)。16种固定组合、双档家具照明与房间反射，数据与流程见 [静态烘焙资产](assets/static-bake/README.md)。

首次室内亮度测试：[降低灯光与降低曝光效果对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/brightness-comparison.html)。保留70张同机位试验画布和4张并排总览，使用当时的原亮度基线。

稳定画面修复：[墙顶斑驳与陶瓷折面前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/surface-fixes.html)。提高离线采样、分 UV 区域降噪，16位照明数据消除暗部量化色带；两处台盆的曲面、平面法线和马桶陶瓷材质同步修正，保留默认灯光与曝光。

当前亮度与装配校正：[过曝、模型穿插与 Z-fighting 前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/exposure-overlap.html)。实际采用原灯光基准能量50%、原室内曝光80%，保存的用户滑块值保持。重做厨房台面并修正衣柜、洗烘柜、餐椅、书桌和门框共面接头；报告含正常画面和独立诊断色横移对比。

家具位置调整：[电视柜贴墙、次卧衣柜两面贴墙与主卧床头柜转向](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/furniture-placement.html)。电视柜默认贴北墙，书房切外挂推拉门时连同电视和物品前移13厘米留出门扇空间，切回平开门后恢复贴墙；次卧衣柜背板、右侧板使用平直接触面，主卧床头柜旋转90°朝东。

新增卫浴与水槽调整：[窄边玻璃淋浴房、洗手台、马桶及厨房水槽嵌平对齐](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/bathroom-rebuild.html)。补齐淋浴围合与五金，台盆改为悬浮木柜和一体内凹盆；厨房盆口与右侧台面齐平，龙头出水口对准盆中心。

当前功能调整：main暂时关闭“保存与账号同步”，进入[T06易用性重做](context/TODO.md#t06)。已有设置只读恢复、数据保留；新调整仅本次浏览生效，暂停自动保存、设置导入导出和账号/云同步。

最新光照调整：[自适应曝光、晨昏天空与台盆/窗边接缝](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/atmosphere.html)。室内按实际画面亮度平滑调整曝光，清晨/黄昏关灯提亮、白天开灯压低；旧1.00/0.92/1.04/0.86仅作初值，太阳方向与时刻保持。清晨朝霞、黄昏晚霞及正午蓝天白云已接入；厨房台面/盆腔增加照明采样，建筑各面独立留4px图集缓冲，全量重算固定照明/AO/反射。室内镜头高度继续为1.0–1.8米。旧[固定曝光与天光报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/daylight-strength.html)保留历史画面。

电脑交互修复：[鼠标松开瞬间闪光的逐帧对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/mouse-release.html)。修正普通画布click误匹配页面时段属性的事件判断，拖动结束保持当前静态光照和反射缓存。用实际浏览器鼠标按下/拖动/松开检查，四时段曝光和光源强度保持。

三维与室内主界面右侧提供独立的“室内灯”状态，亮度调节继续位于设置。清晨、正午或黄昏默认关灯，白天可手动开关；夜晚保持开灯，开关禁用并显示“常亮”，换房间和三维/室内互切保持。两种透视模式均按画面平滑自动曝光，二维图保持固定曝光。旧夜晚关灯记录保留但当前按常亮显示，白天明确灯态仍只读恢复；新调整仅在本次浏览中生效。

[三维夜晚常亮与自动曝光前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/orbit-exposure.html)：三类户型、桌面/手机、夜晚/正午的12组实际画布，三维俯瞰现在复用室内烘焙照明，夜晚能看到已开灯的效果；转动视角及三维/室内互切按画面亮度平滑适应。

枕头细节修复：[主次卧枕头前沿、角部黑点与锯齿暗线前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/pillow-fix.html)。四个枕头的埋入式独立缝边改为连续布面，手机档保留完整轮廓，并全量重算静态照明/AO/反射；曝光与光源强度保持。报告含Chrome/WebKit、桌面/手机均衡、正午关灯/夜晚开灯与2秒重复帧，图像来自实际网页。

楼层资料更新（2026-11-30）：G01官方竣工总平图（2026-10-28）中1—4号楼均标“砼24”，采用**地上最高24层**；平台21—25层保留为差异记录。透明楼栋默认总层数由26改为24，新浏览的楼层上限为24，保留18层 / 3m默认值及既有自定义楼层只读恢复。层数采用官方依据，轮廓、邻户内部与层高仍有示意内容；详见[楼层复核资料](references/phmt/README.md)与[统一配置](src/building-profile.json)。

新增小区与周边环境：[实际网页展示及阳台前后比较](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/environment.html)。四幢24层住宅、中央活动空间、诚业南路/创智街、西侧公租房和相邻街区接入三维场景，城市与山体远景接入昼夜天空球。主画面提供“小区总览”，设置中可切换1—4号楼西端定位；89A按用户指定默认1栋1801，可选1—4栋；总层数随楼栋固定，设置仅保留所在楼层和楼栋选择，旧层高/总层数说明已移除。来源、估算与当前照明边界见[环境建模说明](context/SITE_ENVIRONMENT.md)。

地面闪烁修复：[地面重叠诊断与前后比较](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/ground-flicker.html)。停用道路下方仅差5cm的旧大型底板，外围改为相邻环带拼接，保留关闭环境/平面模式的底板回退；桌面、手机与WebKit的144个诊断视角未再测到旧底板穿出。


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
| [AGENTS.md](AGENTS.md) | 在本项目中工作的具体约束与操作要求 |
| [context/HANDOFF.md](context/HANDOFF.md) | 当前实现、历史决策、验证结果与续接上下文 |
| [context/REQUIREMENTS.md](context/REQUIREMENTS.md) | 用户需求及后续修订 |
| [context/TODO.md](context/TODO.md) | 五项后续目标的状态、子任务、依赖与验收标准 |
| [context/DEPLOYMENT.md](context/DEPLOYMENT.md#分支与发布流程) | main / release 发布流程与部署记录 |
| [context/DEVELOPMENT.md](context/DEVELOPMENT.md#recent-changes) | 开发日志：近期效果提升、功能开发、验证与发布清单，以及历史开发说明 |

GitHub 优先展示所浏览分支的 `.github/README.md`；仓库根首页采用默认分支，当前为 `release`。`main` 中新版看房引导按用户选择保留待发布；`release` 当前仍为 `640878b`（V1.1），候选 `44158a6` 已通过发布前审核，等正式发布指令后再同步到根首页。本文件保留在根目录，供项目维护使用。开始任务前先阅读 `AGENTS.md`、`context/HANDOFF.md`、`context/REQUIREMENTS.md` 和本文件。历史记录中的旧目录、默认值及发布规则以当前指引为准。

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
- 宣传成品、规格和验证放在 [assets/promo/mobile-v16.2-20261126/](assets/promo/mobile-v16.2-20261126/README.md)，网页下载副本在 [docs/promo/](docs/promo/)。最新成品为 60 秒中文配音视频与近景六宫格，旧版保留。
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
