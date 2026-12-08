# 变更记录

2026-12-08冷启动与三维：减少当前状态首开下载，16位PNG采用可逆平面排列，默认夜晚预合成图集/家具值与原合成逐字节一致，原模型与烘焙不改。请求超时改为连续无数据，进度逐块更新，照明/纹理/反射就绪后显示画布。三维剖切按实际高度采样、暴露暗面近似补光并补房间反射，进入室内恢复原映射及照明。默认A三维，明确毛坯/模式链接保持。限速测量不代称真机流量速度；详[COLD_START_CUTAWAY_20261208](context/COLD_START_CUTAWAY_20261208.md)。

本文件按时间倒序保存各轮修改的摘要，原先堆叠在 `README.md` 顶部。每条记录的版本号、资源形态和问题状态**只反映当时**，当前状态以 [README](README.md)、[AGENTS](AGENTS.md) 和 [TodoList](context/TODO.md) 为准。

2026-12-08 v1.2发布包：用户授权清理、简单功能/效果跑测后正式发布。先备份逐文件校验，移除1954个无现用/发布引用的旧runtime文件，共357.28MB，2063现用资源原字节保持。纳入三户型与最新第三版中文配音看房视频/六宫格，宣传链接使用正式根站，main测试入口独立。实际发布与公开验收见[版本记录](context/RELEASE_V1_2.md)。

2026-12-08宣传第三版：删除独立天光/采光宣传项，重录9个室内机位，家装覆盖客厅/厨房/主卧/卫生间/书房/次卧，室内画面按1.35倍剪辑；10秒毛坯改为客厅/书房/主卧三机位。全片仍60秒，柔和中文配音与字幕按新房间分镜重做、声音原速；六宫格替换采光卡片，正式网址二维码保持。仅更新宣传，未删除应用功能或推进release。

2026-12-08宣传修订：视频、六宫格、封面与宣传页去掉“主干”等项目分支字眼，改用“看房实录”“扫码开始看房”；二维码和主要开始看房入口统一指向正式网址。配音/音乐保留原AAC字节，60秒分镜与场景不改。二维码从成品实际解码，素材仍只更新main，不自动发布应用。

2026-12-08：主干宣传素材按“找到你家那一套，走进去，再和家人一起看”重新设计。更新60秒柔和中文配音/字幕/轻音乐视频、1800×2400六宫格与封面，实际拍摄89A/B/C及最新65C衣柜，保留10秒毛坯漫游；阳台同机位白天关灯/夜晚常亮。main宣传页及仓库main首页采用预览链接，正式release不变。[查看新版素材](https://aimspike.github.io/HangZhouPHMT/preview/main/promo/) · [分镜与验证](assets/promo/main-20261208/README.md)。

2026-12-07：65C次卧衣柜由北墙1.40×0.40m改为西北角0.76×0.58m、柜门朝东，保留1.20m床与原墙/门。床北通道约0.78m，开柜后独立操作区约0.65×0.76m；床南约0.55m、床尾含停靠门硬件约0.60m及储物容量减少继续明确，AUD-12不标完全解决。两朝向v2照明/AO/反射更新；新增`?verify=mobile`持续采样、横竖屏/控件/恢复记录。按用户要求采用手机模拟检查，实体温度、系统内存及真实微信内核仍待验；正式release保持。[方案与验证](context/AUD12_CLOSEOUT_20261207.md) · [手机验收指南](context/MOBILE_RELEASE_ACCEPTANCE.md)。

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

璞荟铭庭 89-A / 89-B / 65-C 户型的平面图复原与三维浏览项目。支持西边套与东边套镜像，设置切换或用 `?side=east&decor=a` 打开东边套；世界太阳朝向保持，东侧日光与反射独立烘焙。页面标题中的 V16 只指 2026-11 的资产重建轮次，不是产品版本号。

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
