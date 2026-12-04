# 发布信息

## 发布前审核与准备（2026-12-04，不推进release）

公开验收已完成：报告提交b6284d5经Actions47247630357成功部署，438内容文件全hash及1440/390/320/740四宽筛选、翻页、海报和36秒视频播放/每宽7点跳转通过，零页面错误。公开三应用入口按Pages隔离转换与冻结候选44158a6一致，worker/inventory保持；Git远程及正式站release仍640878b。证据validation/release-review-20261204-{public,deployment}.json。后续验收记录提交不改应用、报告或媒体字节。

固定应用候选44158a6，相关会话已完成；本轮独立576请求组合/388稳定画布、84布局、6调试组、14缓存/故障、公开6页/12状态、scope与当前图册104资源通过。2063本地资源hash与最终任务同字节公开全量证明一致，11项Pages装配通过。新增审核报告、新六宫格与36秒无声展示草稿及版本说明；本轮只更新main文档/报告/媒体，不改应用，不建tag或GitHub Release，release仍640878b。AUD-12柜前0.38m限制、真机验收与素材采用/正式指令继续保留。详见[审核记录](RELEASE_REVIEW_2026-12-04.md)、[版本说明草案](RELEASE_NOTES_DRAFT_2026-12-04.md)及[在线报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-review-20261204/)。

功能8137572b95f34d8dfc5271cbf28d960997a497e2已部署main并公开验收。三套入口、worker/inventory按Pages隔离转换匹配；唯一变更common全SHA256核对，实际gzip 97,501字节，1542未变资源继承25605ec公开基线。B桌面/手机16个时段状态逐帧、三户型旧记录/URL24组合及跨户型手动灯态、手机冷/热/已访问离线通过。报告6文件/四宽64选择、2条实际曝光曲线和全部画面解码通过。0页面错误/站外依赖/设置写入；release Git与公开元数据仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。后续验收记录提交不改已验网页/图片/runtime字节。

## 三维常亮与时段过渡（2026-12-03，main公开验收通过）

2026-12-03按用户新要求：普通三维/整栋/小区总览的室内灯全天强制常亮，覆盖旧白天默认关灯规则；室内漫游白天仍默认关、允许手动，夜晚常亮。daytimeLights单独保存本次手动选择，三维强制值不覆盖它；模式往返、旧设置只读和URL/cross-family灯态按此分离，账号设置写入继续暂停。

切时段调用autoExposure.beginTimeTransition，当前漫反射烘焙就绪即可参与测光，不等待反射完成；反射继续按原规则加载。短期稳定等待60ms/采样100ms、提亮1.15EV/s/压暗1.35EV/s、时间常数0.35s，最长4秒后回普通速度。整个过程不跳设曝光，不更改曝光范围；普通相机运动仍原250ms/450ms/0.42及0.65EV/s策略。几何、UV、照明/AO/反射资产和所有原烘焙input hash保持，无需重烘焙。

本地三户型×PC/手机/WebKit/缺扩展12组合共96时段状态，逐帧最大曝光步0.0675EV（50ms上限），B20实际鼠标/松手/平移仍通过；旧设置/URL24组合及跨户型灯态通过。相同灯控规则下单独对比旧/新曝光：B桌面夜→正午进入稳定值±0.12EV的时间，三维3.90→1.63s，室内5.47→1.87s；手机三维3.84→1.51s，室内5.28→1.85s。每次计时含当次加载/解码，不代表固定网络或真机性能。详见quality-report/orbit-daylight/及validation/orbit-lights-transition.json/gzip；报告图区分真实旧网页关灯vs新常亮画面、以及相同常亮规则下仅换AE实现的曲线。main开发，不发布release。

公开部署验收在push后另记录，release保持640878b81259a5eceeb9f7caa5a9b27c6b33ae07。

## 接缝闪烁、调试与65C（2026-12-03，main公开验收通过）

修复地坪/墙角/窗框同向共面覆盖与厨房吊轨顶盖，设置增加三角面归属、线框、法线、深度及原始面对照；诊断不进入曝光/反射。65C床宽1.20m、沙发朝向/小餐吧、厨房双片收叠、马桶与淋浴区重排。C毛坯/家装高/手机与两朝向照明/AO/反射完整重算，A/B actual scene逐字段和光照PNG字节保持；原墙线/门洞/平台/模型定义保持。图册REV05为21页、18图/6CAD，逐页渲染目视，网页实黑标记明确结构待核。

本地8组C布局、16组B/C门扫掠与连续通行、12组调试/材质几何恢复、48组三维/室内实际拖动/松手/平移通过；完整高度建筑有效共面重复A/B/C 690/665/494→0，微米Float32残差单列。B20组正常画面移动/灯态/兼容回退保持曝光与照明更新；C五种浏览条件冷/热/已访问离线缓存通过，WebKit离线导航不宣称。1543内容资源/40模型往返、11项Pages、两C包4px图集gutter、图册hash/字体及四宽报告检查通过。手机/WebKit均为软件模拟；次卧柜前0.38m局部受限仍保留，真机持续性能未验。

报告：quality-report/c-redesign-debug/。功能41ecdc2d7d0f0a1cbcc2736cc1ccf8f718c85387已部署main并公开验证：三套入口按Pages隔离转换、worker/inventory逐字节一致；171变更资源全hash匹配，1372未变资源继承已验基线且inventory逐项保持。报告280文件/四宽104选择、图册104文件/四宽/21页打印与来源检查通过。89B桌面/手机两方向三维/室内8移动组合与四调试模式/几何材质恢复、触屏轻点查面通过；C四组布局/方向、夜锁、门扫掠/关闭、实黑标记、PC/手机冷/热/已访问离线缓存通过，零页面错误、站外运行依赖或设置写入。release Git与公开元数据仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。后续验收记录提交不改变已验网页、模型、照明、报告或图册字节。本轮还收录已完成的AUD-11公开验收证据，功能935ac90的原报告与室外修复字节保持。


## 默认家装、65C通路与89B侧墙（2026-12-03）

功能`990d903faab5cc18d04e1760bc066917a6471ab9`已部署[main测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/)。无明确装修选择时默认家装A；显式毛坯与有效旧选择按规则恢复，保存账号继续暂停。65C沙发移至两卧室门之间，主要连续路线最窄约0.918m；89B按W01第9页补回b-wall-09实墙，平台外沿仍开放，当前图册REV04同步。见[前后画面报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/sofa-wall-20261203/)及[完整修复记录](SOFA_WALL_DEFAULT_20261203.md)。

本地16组几何/两镜像、160灯态、14启动组合、40移动镜头与松手、36兼容照明状态、9横屏命中和16隐藏家具状态通过。B建筑与毛坯/装修全量、C仅装修重新烘焙；A室内和C毛坯保持。1543资源/40模型、13,320量化边缘、11项Pages装配和21页PDF/18图/6CAD通过。

公开3 shell按Pages隔离变换一致，inventory/worker一致，1543资源108,661,895字节全hash匹配；14启动、4组PC/手机画面与墙遮挡、6组冷/热/已访问离线缓存通过，0页面错误/站外依赖/设置写入。报告16文件、图册104文件及四宽/18图字体检查通过。默认家装冷开HTML+runtime的Resource Timing压缩响应体：桌面A/B/C约8.156/7.961/7.121 MiB，手机约6.373/6.347/5.526 MiB；不含请求/TLS开销，不代表加载秒数或真机性能。证据`validation/sofa-wall-*.json`、`default-decor.json`。release Git及公开元数据仍`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`；后续验收记录不改变已验应用/模型/烘焙/图册/报告字节。手机/WebKit均为模拟。

## 手机横屏AUD-10 main验证（2026-12-03）

功能`f4acfbbc3bcfa05e969c86aa321ac2ac843c2217`已部署[main测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。横屏将整栋/小区入口横排放在缩放工具上方，最小间距8px，时段/快捷/灯控/场景与缩放触控高度44px；左右/底部safe-area、短可视高度方向键与装修快捷避让、设置面板适配。仅主模板CSS与A/B/C三shell改变，1543个runtime、worker/inventory、模型/烘焙不改，无需重新烘焙。

本地Chrome三户型10视口连续旋转30组、WebKit重点10组、桌面鼠标6组、夜晚窄屏/短高/安全区9组，共55组合189布局状态16855控件点命中，零矩形遮挡/越界/横溢出。WebKit同一进程多次resize有停滞，独立浏览器从竖屏到目标尺寸单次旋转重验；不宣称其连续resize压力通过。资源完整性/40模型往返及Pages11项通过。证据`mobile-landscape{,-webkit,-desktop,-night}.json`、`mobile-landscape-resource-packages.json`。

公开3 shell与Pages装配逐字节匹配，inventory/worker与ce93a05保持；未重复下载原模型/图片。Chrome三户型×390竖屏/568横屏/740横屏/568安全区共12组、WebKitA两问题横屏2组，共70昼夜/三模式布局状态，实际触屏＋/－只缩放、场景/恢复独立、灯控夜锁/设置/选房通过，0页面错误/站外依赖。证据`mobile-landscape-{deployment,public,webkit-public}.json`。AUD-10已关闭；AUD-11/12继续P2。手机/WebKit/安全区均为模拟，真机微信未验。正式release仍`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，后续证据提交不改变已验网页与资源。

## 发布前准备（2026-12-02，正式版保持）

候选main cab49c00a8fbfe76950ad182edea87061a4e0f40，相关修复/资料会话已完成；AUD-09公开验收关闭，AUD-10—12仍P2。全1543本地资源hash、公开三入口/worker/inventory、11项Pages装配/隔离通过；release640878b是候选祖先并保持原值。候选与已验公开应用9b109b0仅记录差异。本轮只提交准备文档与报告，不推进release、不建tag/GitHub Release；旧11-26宣传素材不能冒充新候选。见[准备文档](RELEASE_PREPARATION_2026-12-02.md)及[在线准备报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-preparation-20261202/)。

## AUD-09兼容照明与移动镜头 main 验证（2026-12-02）

功能`48cb2b3`及报告换行hash修正`9b109b0504f3c50522fb23b7d4806a339b5856f0`已部署main。兼容照明修正实际分房间clone仍读黑色占位的问题，失配时保留Cycles天空/灯光间接基底、当前门段日光遮挡及场景反射；加载整组提交、过时请求不覆盖当前状态。仍明确标记compatible而非固定匹配，不改变原模型/烘焙/曝光范围/灯倍率，默认三套夜晚同机位/.85曝光/固定天空时间像素差0。

公开三应用入口按Pages装配逐字节一致，唯一新common、worker/inventory及[P1修复与移动证据报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/p1-lighting-motion/)80文件全部匹配。1542未改资源inventory与已验141c9eb基线一致，未重复下载原图/模型。公开PC/手机三户型×两镜像×正午/夜晚合法灯态108门/顶面/墙材回退状态、B20实际移动场景1133渲染帧、报告1280/390/320/740四宽三对比与8选帧控件通过，0页面错误/站外依赖。证据`compatible-deployment.json`、`compatible-lighting-public.json`、`camera-motion-public.json`/gzip原始采样与`compatible-report-public.json`。

本地504回退状态、236移动场景15358帧（包含全部29实际房间）、144地面深度视角0穿出、594慢包/交错帧、64家具显隐状态、缓存/已访问离线、三套standalone和Pages11项通过。手机/WebKit/缺扩展均为模拟，任意材质多次反弹仍近似，真机/持续性能未验。TODO仅关闭AUD-09，AUD-10—12继续P2。编码传输量测明确关闭SW/HTTP缓存：B夜晚室内冷开8402544字节、首次改门1269788字节；另起SW上下文54 runtime请求均命中独立缓存，Page CDP不能观测worker自行请求的HTML，热导航总字节如实留空，不将0观察值当实际0网络。见`compatible-network-public.json`。release保持`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，后续证据提交不改已验应用/报告。

## 资源传输v2与制作标准 main 验证（2026-12-02）

功能7afd0f6652c182a8f0426dfb447a97c12ade675d已部署main，Actions46876610645成功。已授权合并保留本地床头验证、远程家具显隐/紧凑地址与楼号/图册校正。在线版manifest v2采用家具索引差分、原量化模型内置zlib、选择性PNG无损传输、兼容光照256KiB通道包；原模型/PNG通道值/UV与烘焙保持。相同common跨户型同URL，metadata/引擎/common并取、索引与模型并取；首次HTML不重复下载，缓存180MiB/2048条近似LRU/核心代码优先。RESOURCE_STANDARD.md及AGENTS/README/CI检查固化后续标准，pako2.1.0同站提供并保留许可。

与同场景e06e5ac基线的本地实际gzip发送正文：手机A8.518→6.669MB、B8.402→6.630、C7.446→5.828，降21.1–21.7%；桌面10.815→8.544、10.398→8.326、9.438→7.517，降19.9–21.0%。热访问约52.0/44.4/44.1KB、runtime网络0，正午改门回退请求218/209/158→9/9/7；数据含少量独立房间反射请求。相同机位/曝光/天空时间24画布对比，23组全部通道差0，B桌面正午客厅5通道仅差1/255如实披露，其他无差；40模型LOD、六索引、1411原PNG及原输入完整验证。缺ANGLE/HDR/depth、WebKit、无缓存API、缓存拒绝、16秒慢加载、503/模型与回退包损坏、已访问断网通过；Windows WebKit离线导航不宣称真机通过。

公开三HTML与Pages装配、worker/inventory和1543个runtime资源共109229071字节逐项hash匹配；真实线上编码抽样A手机索引194338B、沙发模型221429B、共同代码90947B、回退基础包255424B。报告四宽度/五资源字节通过，scope仅preview/main、release无controller、共享引擎缓存与部署元数据不缓存通过。证据resource-opt-public-assets/report-public/scope-public、resource-optimization、resource-png-lossless及resource-opt-*验证；应用公开冷/热/两侧/昼夜/反射/回退/断网验收另见resource-opt-public-loading.json。模拟不称真机微信；正式release640878b81259a5eceeb9f7caa5a9b27c6b33ae07保持。后续证据提交不改已验应用和资源。

## 床头与开门分侧 main 验证（2026-12-02）

功能7a67ec6cfcb6a989afbe5b10a26cdf81cc2db352已部署main。公开A/B/C入口与Pages装配逐字节一致，1513个runtime资产115774333字节全量匹配；worker/inventory一致。公开B/C×PC/390手机×两镜像8组床头实墙/软包背面接触/门洞墙与停靠墙分离、门全扫掠/关闭无缝/全房间连续通行、112灯态、夜晚常亮/三维与室内曝光、原建筑快照和0写入/0站外依赖通过。A原床头高/手机两镜像4组也通过。报告四宽36图引用/33文件字节一致，含三张床与上一轮直接比较。证据headboard-{deployment,deployment-assets,public,a-public,report-public}.json。A线上instrument路由初次continue覆盖common补丁，改fallback后完整通过；直接公开无注入启动/静态照明也核对ready无error。release640878b与feature2bbbfe1保持；后续记录提交不改已验应用和图。

## 家具显隐光照与紧凑房屋选择 main 验证（2026-12-02）

功能`561e1ed60f0e06306097d79d9fb88f6c1049a38f`已部署main。家具显隐只控制对象可见性，固定照明/AO/反射继续按装修预设选择；真正毛坯/家装、材质/门变化维持原匹配/回退。房屋选择楼号/楼层/户号同排三列，桌面选择区208→91px、手机220→95px，点击高度36/40px。原模型/墙线/烘焙资产不改。

公开A/B/C三入口、worker/inventory和3个新common bundle逐字节匹配；1511未改资源的inventory与此前全量公开验收基线一致，未重复下载原图片/模型。公开PC/390手机三户型×两朝向×室内/三维64显隐状态768帧、隐藏时42灯态、材质回退/真正预设切换/自适应曝光通过，0页面错误/站外请求。用户当前3栋402、89B夜晚室内原URL按真实控件连续隐藏/恢复/隐藏36帧通过。公开房屋选择四宽+WebKit13组、标签/键盘/无溢出通过。本地另有WebKit/缺扩展，共112显隐状态1344帧、84灯态、B缓存及已访问离线和Pages11项通过。手机/WebKit/缺扩展均为模拟。证据`furniture-visibility-{deployment,lighting-public,user-url}.json`和`residence-compact-public.json`。release仍`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`。

## 房号入口与89B餐区 main 验证（2026-12-02）

功能726fba7b276eb336b320c4bc05664170946955f0已部署main（Actions46860776880）；公开三个应用入口按Pages隔离装配比对一致，1514个runtime资源115096770字节全量hash匹配，worker/inventory一致。公开PC/390手机共32组楼栋×户号切换通过，真实户号与模型/镜像/环境高度联动、跨页装修/时段/白天灯态/视图保留、夜晚常亮与无写入通过。报告43文件（42图）逐字节匹配，1280/390/320/740四宽各16组对比切换和8光照图通过。证据residence-{deployment,selector-public,report-public}.json。release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。户号地理朝向仍暂定，面积精确记录限18层16样本，其他层为明确标注的同列参考。

本地80组地址、232房间选择、440实玻璃配准、160固定光照状态通过；B连续通行最窄0.930m，A/C照明图与B毛坯照明保持。公开效果报告：`/preview/main/quality-report/residence-dining/`。后续仅验收记录提交，不改已验应用、图片或runtime资源。


## 中间套家装A与门停靠 main 验证（2026-12-02）

功能0859d2ef39e37c520f631b019b5bdb8ad3661d55已部署main。公开A/B/C三HTML与Pages装配逐字节一致，1513个runtime资产115682179字节全量匹配（所有状态总量，不是首开下载）；worker/inventory一致。公开PC/390手机B/C八组朝向几何、112灯态、门全扫掠/闭合、全房间通行、夜晚常亮与三维/室内曝光、建筑快照/屋顶及0写入/0站外依赖通过。报告四宽1280/390/320/740、30图（含两张来源页）与30文件字节匹配。证据validation/middle-decor{,-public,-deployment,-deployment-assets,-report-public}.json。release640878b、feature2bbbfe1实际部署保持。后续记录提交不改应用与资源。


## 资源按需加载与独立缓存 main 验证（2026-12-02）

功能`88f57a000a15d83553ad6a9ba8b083b959e2019c`已部署main，按用户要求覆盖单HTML约束。A/B/C入口约174/137/135KB，独立hash资源按当前户型/设备LOD/装修/时段/镜像/房间反射请求；正常固定态不下载兼容图，变更门/材质后才取。原模型/PNG/烘焙输入不变，相同机位曝光的三户型画布像素差0。网页资源独立CacheStorage与设置账号分离，后者继续暂停。

公开HTML与Pages装配逐字节一致：A SHA256 `4f20171928c10855a15cd8b2a64b4181c280ab41465d4ee510c4b4d833f3bbdf`，B `aa7c47f729c811a23bf9671b0d3e97b1592c3d595649086c0d75525beddff594`，C `38a125e0efab94c5d3339cacbfa412197ab02ae9fc889065c95fb1b107b064d3`。1513独立资源115397836字节全部hash/体积匹配，worker/inventory一致。worker scope只到preview/main，release不被控制；跨户型engine复用，deployment元数据不缓存。公开PC/390手机×三户型六页完成冷/热/状态/两镜像/反射/兼容图/已访问离线重载、纹理/快照/屋顶0缺口、夜晚常亮和曝光、0设置写入/0站外依赖通过。报告四宽/5资源匹配；证据`resource-deployment-{html,assets}.json`、`resource-loading-public.json`、`resource-scope-public.json`、`resource-report-public.json`。

本地15类环境用例含PC/390/缺ANGLE-HDR-depth/WebKit/禁用SW三户型，按需资源、热缓存、Chrome已访问离线、慢网16秒/503/缓存拒绝/家具失败重试、旧guest/account记录只读和0云请求通过；房间导航六页232次、Pages11项通过。Windows WebKit离线导航模拟internal error不宣称通过，在线缓存/渲染已验。旧版e90273c vs新家装首开gzip发送字节：A36.89→9.05MB，B38.33→8.79MB，C32.50→7.63MB；新毛坯4.19/4.67/3.74MB，热访问约51.3/44.1/43.8KB且runtime网络0。不等同固定时间/真机性能，明细见[下载与缓存报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/resource-loading/)。release640878b与feature2bbbfe1不变，后续验收记录提交不改应用资源。

## 房间导航置顶与移除楼层透明结构 main 验证（2026-12-02）

功能`869ccff2fe86d06c8d3e9a8a047a1ee5768ca977`已部署main：房间选择是设置首区，由各户型实际rooms生成A10/B11/C8入口，补回玄关/过道，排除设备台；点击后选中/材质同步，相机落在本房间内可通行处。删除楼栋/楼层/透明结构/高度说明整组；户型与朝向保留，原缓存只读、旧floorLevel/showBuilding忽略，实际环境与整栋/小区取景保持，未改室内几何和烘焙。

本地15环境406次按钮选择，公开PC/390手机×A/B/C六页232次选择，覆盖两镜像/桌面三模式、房间内落点与通行、顶部顺序、旧控件/透明scene为0、旧缓存不写、跨户型跳转、夜晚常亮和曝光、全部纹理/快照/屋顶0缺口/0外部依赖；file离线六页和Pages10项通过。见`validation/room-navigation{,-mobile,-offline,-public,-deployment}.json`。手机/微信UA/WebKit均模拟。

公开三HTML与Pages装配逐字节一致：A SHA256 `016fd6967ea0964b062c47981cf2ddb8ea0f9fb5b2a45839998cf9bc6df62e25`，B `8b2d157bfd9ac709463b1dac70e63a1b00cd4c019ac70d5f344b6c6e319bd76d`，C `134cdafd0c3642b38504dcd43b9891766d459501c7b48a4c5febb4881763f2d2`。release640878b和feature2bbbfe1实际部署未改，后续验收记录提交不改页面。

## B/C 中间套与外表面配准 main 验证（2026-12-02）

功能`92359bc1b7e34bdec996f176525976aca9f39ce6`已部署main。B/C分别按W01第9/10页米制平面和窗改开口生成所在楼栋外表面，南侧定位、窗列/阳台、同层邻户剖切、整栋线框及原图/镜像配准；公共核心与具体楼号/门牌仍为示意。室内墙/门/家具和全部离线烘焙资产保持，夜晚常亮与自适应曝光保持。

本地10环境288次实际窗面比较、非重叠楼板/暴露侧墙源检查、PC反复切楼号楼层内存稳定、三户型PC/手机6页离线回归和Pages10项通过。公开B/C×PC/390手机4页原图/镜像、1/18/24层、楼号、整栋视野、窗面宽高/位置、屋顶/快照、烘焙/PBR/曝光、夜晚常亮、0保存写入/0外部依赖通过；[公开报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/middle-envelope/)16张实际画布和两页原图、四宽1280/390/320/740与20资源字节检查通过。证据`validation/middle-envelope{,-sources,-offline,-a-budget,-report,-public,-report-public,-deployment}.json`。手机、微信UA及WebKit均模拟，非真机。

公开HTML与本地Pages装配逐字节一致：A SHA256 `832cda1c611e15d1f214b8b5d064fd230e6934fed17cfd2793c0702a12702af1`，B `34dbf7e202043d1d91fa8431aaedeab7f948cb1dd05451c714030947cb286f9d`，C `b98674887a355e879bc1e1b10d4707f9cf9edb4e4757dddf521f3579d2ddc899`。正式release保持`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，feature保持`2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4`。后续验证记录提交不改变已验应用或图像。

## 三类户型与镜像 main 验证（2026-12-01）

638a286完成89A东边套，ee29902完成89B/65C独立模型、家具、灯/太阳/天光/AO/反射及镜像和户型切换。已部署 `/preview/main/`、`/preview/main/apartments/b/`、`/preview/main/apartments/c/`，各为独立自包含HTML。B/C按W01第9/10页、外侧尺寸链校准，未标线位/门窗节点和楼内定位保持估算；900mm内衬墙保留，平台/生活阳台未来封窗不采用。默认A西1栋1801保留，新户型不编造门牌。保存账号继续暂停，Pages嵌套文档存储前缀隔离。

本地Chrome桌面/390/320/Windows WebKit和HDR/depth/ANGLE缺失共320灯态，闭合/扫掠/家具/连续漫游/屋顶、离线单HTML、A回归、850模型拓扑与Pages10项通过。B/C427/313面，四包4px编码gutter13320边缘验证通过。

功能提交ee29902已部署main。公开三套HTML规范化内容与本地Pages装配逐字一致（A57,941,244/B58,471,526/C50,431,698字节），报告9资源匹配；桌面/390手机模拟两户型128灯态、室内机位/门/屋顶/原图镜像/跨户型跳转全部通过，0页面或shader错误/0外部依赖请求/0保存写入。见validation/apartment-families-public.json、apartment-deployment.json。首次公开检查的测试脚本在导航未加载完成时访问houseBoot，已修正等待URL和启动对象就绪，完整重跑exit0。release640878b实际内容与Git一致，feature2bbbfe1保持；后续证据提交不改变已验应用。手机/微信UA/WebKit为模拟，非物理真机。

公开HTML SHA256：A ed12deca5b0cfcdefc12fe19e4ce260539885648258714d6cdad734cb8d4d5a3，B 5c7a15c92fe89682e38c7e52fe7422b5e748d3d98197ed6419329a43ec7b5dca，C 076285045365dd5ac713733ea7371a68e816aba96c2fc8e0340bb3a71a5a1fbf。


## 89A窗高、窗边齐平地坪与固定层高 main 验证（2026-12-01）

功能提交[`de0ab34`](https://github.com/aimspike/HangZhouPHMT/commit/de0ab34b39fb16179f08076b23a0b70048954f6a)已部署[main三维](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。按指定专题册第12页三层调整后立面的相对比例，将旧2.30m窗顶校准为约2.20m，原平面洞口/宽窄分格保持。底框由+0.05m下沉至-0.0235m，25mm下框顶与地板+0.0015m齐平，新增40mm宽living地板回口填至框内侧，消除原水平空隙与48.5mm竖向透空。回口使用同一房间地板材质、连续世界木纹UV及独立uv2，完整参与灯光/日光/天光和Cycles烘焙；未恢复已拆除的窗下墙、木窗台或跨洞踢脚线。

现有G01总平能确认24层及女儿墙/楼梯间标高，W01调整后立面未标完整窗高；未找到标准层高直接标注。层高固定沿用3.00m项目模型值，室内净高2.80m单列；图面约107—108px窗高/148—149px层间比例约0.725，仅作为窗顶约2.20m的近似校准。页面移除层高滑块，旧storeyHeight不参与当前渲染，原存储记录不改写。资料证据见`validation/window-height-source-review.json`，未把女儿墙总高除24或平面2900mm当作层高。原公开PDF和B/C数据保持。

新建筑134mesh/roof131，回口接收体120；完整重算73组219回退图，实际毛坯/A双档场景全量Cycles243.7秒重算124照明/AO/反射图，家具high/mobile149722/112727样本。生产71个可见建筑uv2与导出完全一致。太阳方向/时刻、曝光及存储暂停保持。当前平面SVG/PDF/PNG与两套图册A注记/镜像/下载同步，8＋38页PDF渲染目视、204资源/ZIP/hash/书签和4视口交互通过。

本地4视口各30地板射线无空洞、主地板/回口/下框顶齐平、木纹连续；4视口32灯态、5环境固定层高与4组历史设置只读恢复、PC/手机/缺HDR-depth/WebKit共64固定状态、画质回退、单HTML离线、门/家具/屋顶0缺口/0写入与Pages8项通过。公开[前后对比页](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/window-89a.html)以a293e60为基线，新增“窗框与地板近景”，24张同机位/曝光WebGL图加原立面共25资源hash、1280/390各12组合与链接通过。手机/微信UA及Windows WebKit为模拟。

公开应用规范化SHA256 `452f9cf9a98b46ec442fd1810b325ade735140864f8606901f186e6eb32641be`与本地Pages装配一致，复原SVG/PDF/PNG及两套图册204资源匹配。`window-89a-public.json`4视口地坪共120采样零空洞、下框齐平/木纹连续/固定3m、219图/13PBR/32灯态/门/家具/屋顶/0写入通过；证据`window-89a-deployment.json`、`window-89a-report-public.json`与`floor-plans/room-plans-public.json`。`building-height-public.json`公开5环境与4组历史恢复专项通过，固定层高3.00m、旧3.5m不参与渲染、原记录只读保持；测试清理逻辑在关闭页面前注销提示框处理器，重跑正常退出。

仅main，release保持640878b、feature保持2bbbfe1。后续证据提交不改变已验应用、图纸或烘焙。以下旧可调层高、2.30m窗顶与悬空下框记录由本轮覆盖。

## 89A拆除窗下墙、完整落地窗及图纸同步 main 验证（2026-12-01）

功能提交[`2cbe0b3`](https://github.com/aimspike/HangZhouPHMT/commit/2cbe0b35cf27df65ff810024edef595af5534114)已部署[main三维](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。用户最新明确要求拆除墙面改落地窗并修改图纸，本轮以此覆盖此前保留900mm内衬墙的模型表达；89A客厅窗下墙/内衬墙、木窗台及悬空踢脚线已删除，玻璃通至近地面。宽幅玻璃＋北端窄列上下分格、当前西边套镜像、横向洞口及其他墙门保持，阳台/南北平台继续开放。原始PDF不改，B/C图纸数据与bd789d6逐项一致。

[户型图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/floor-plans/#A)的A默认显示“当前落地窗修订”，当前图及镜像清除原窗下墙粗线；[全房间图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/room-plans-2025/#A)的A整套与房间图去掉内衬墙符号，三维对应复原平面同步。18＋68SVG/PNG、8＋38页PDF及ZIP均重新生成，原件/历史资料继续可追溯。全46页PDF渲染目视，38书签、无溢出、哈希和ZIP一致通过。公开两库58＋146资源共204项与本地匹配，4视口版本/镜像/房间筛选及下载/链接通过，证据`floor-plans-public.json`、`room-plans-public.json`及对应archive/local记录。

浏览器导出新建筑133mesh/roof130，完整重算72组216回退图；实际毛坯/A桌面手机场景全量Cycles重算124张固定照明/AO/反射，最终250.0秒，家具high/mobile独立149722/112727样本，70个可见建筑uv2与导出一致。四时段曝光、太阳方向/时刻、存储暂停规则保持。本地4视口各28条真实场景射线零窗下墙/窗台/踢脚线遮挡，玻璃碰撞正常；4环境64固定状态、画质与HDR-depth回退、单HTML离线、屋顶0缺口/门扫掠闭合/家具通行/0写入、850份家具拓扑和Pages8项通过。手机/微信UA及Windows WebKit为模拟。

[实际前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/window-89a.html)以bd789d6保留矮墙版本为基线，16张同机位/曝光WebGL画布＋原立面摘图。公开17资源hash与1280/390各8选择/链接通过；公开应用4视口共112条无遮挡射线、216图/13PBR、32昼夜灯态及门/家具/屋顶/0写入通过，无页面错误或外部依赖请求。公开应用规范化SHA256 `c9d2cf1e66d35263a80b1be9d4639d84a4df8b59e028be5314e7c3739416822b`与本地Pages装配一致，复原SVG/PDF/PNG公开内容匹配。证据`window-89a-public.json`、`window-89a-report-public.json`、`window-89a-deployment.json`。

仅推main，release保持`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，feature保持`2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4`。后续证据提交不改已验应用、图纸或烘焙。以下保留矮墙条目已被本轮用户最新要求覆盖。

## 89A窗按指定PDF调整后立面纠错 main 验证（2026-12-01）

纠正提交[`41684d0`](https://github.com/aimspike/HangZhouPHMT/commit/41684d025c662d0351a23e2c3f9e9aa1235eea58)已部署[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。以用户指定专题册第12页/W01第8页“外窗：89方边套户型，客厅900mm高窗台窗户变更为落地窗”的调整后立面为准，纠正上一版三等分及整宽横框，改为一块宽幅通高玻璃＋窄列上下分格，900mm横框仅在窄列；当前西边套镜像外侧正视左窄右宽。同页要求的900mm高内衬墙保留，生活阳台和南北设备平台不封窗。约2:1宽窄比例和未标窗净宽/完整窗高/节点厚度明确为近似，不冒称施工图。

新建筑快照134mesh/roof131；浏览器重导出后完整重算73组219张回退照明、太阳和天光，再导出实际毛坯/A双档场景，全量Cycles重算124张固定照明/AO/反射，不复用旧反射。复原SVG/PDF/PNG同步。其余门窗洞口、墙线、屋顶轮廓、太阳方向/时刻及曝光保持。本地4环境64固定状态、4视口各8灯态/屋顶0缺口/门扫掠闭合/家具通行/0写入、画质扩展回退、单HTML离线、850份家具拓扑及Pages8项通过；桌面/手机/WebKit为模拟。

[原图、镜像及实际前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/window-89a.html)直接收录指定PDF嵌入立面IM63.jpg，16张前后实际WebGL截图以6d0a2e3错误分格为基线，同机位与曝光。公开17资源hash、1280/390各8选择/链接通过；公开应用1280/390/320/740各8灯态、局部分格/衬墙/无封窗、219图/13PBR/屋顶/门/家具/无写入通过，无页面错误或外部依赖请求。公开应用规范化SHA256 `17864d7a039cab7553870efb4f31a29d1aa9d6727b231491c18a917d525e0157`与本地Pages装配一致，公开复原SVG/PDF/PNG匹配。证据见`validation/window-89a-source-review.json`、`window-89a-public.json`、`window-89a-report-public.json`及`window-89a-deployment.json`。

仅main；release保持`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，feature保持`2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4`。后续证据提交只更新记录，不改已验应用、图纸或烘焙。以下上一版条目仅供追溯，分格以本轮纠正为准。

## 89A客厅2025落地窗模型修正 main 验证（2026-12-01）

功能提交[`d874654`](https://github.com/aimspike/HangZhouPHMT/commit/d8746548f4107edc937cd9ca16213137fb6ee535)已部署[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。按W01第8页将客厅侧窗改为外侧落地玻璃、内侧900mm高实体衬墙；生活阳台/南北设备平台不封窗，原洞口位置/宽度及其他墙线门窗保持。外框边缘限制在洞口内，避免与外墙共面闪纹。窗框分格、墙厚/安装位置及窗顶为近似表达，不当作竣工节点。

新建筑快照135mesh/roof132，完整重算73组219张灯光/太阳/天光回退图，按真实毛坯/A桌面手机场景全量Cycles重算124张固定照明/AO/反射；16状态、16位编码、旧门/材质/顶回退规则、太阳时刻/方向与四时段曝光保持。本地4环境64固定状态、4视口32昼夜灯态/屋顶0缺口/门扫掠闭合/家具通行/0写入、画质与HDR-depth缺失回退、单HTML离线、850份家具拓扑、Pages8项通过。证据`validation/window-89a-data.json`、`window-89a-local/static/render-quality/offline.json`及`static-bake-data.json`。

[实际前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/window-89a.html)含室外/室内、桌面/390手机模拟、正午关灯/夜晚开灯16张实际WebGL画布，同机位/FOV/曝光，无后期调亮。公开16图hash、1280/390各8切换及链接通过；公开应用1280/390/320/740各8灯态、窗体分层/无跨洞共面、219/13PBR/屋顶/门/家具/无写入或外部请求通过。手机/微信UA/WebKit均为模拟。公开应用规范化SHA256 `da9edb58022d701b5c9d6b1343fbbeb889827e64a2df3d50a2403efb1f29a367`与本地Pages装配一致，公开复原SVG/PDF/PNG匹配，见`window-89a-public.json`、`window-89a-report-public.json`和`window-89a-deployment.json`。

仅推main；release仍`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，feature仍`2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4`。后续证据提交不改变已验证应用或烘焙。

## 全户型与窗改整理图册 main 验证（2026-12-01）

资料提交[`c95d4b5`](https://github.com/aimspike/HangZhouPHMT/commit/c95d4b536ee2466fbcb54a0721afff535bd21859)已由[Actions 46550043904](https://github.com/aimspike/HangZhouPHMT/actions/runs/46550043904)成功部署。新增[全户型图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/floor-plans/)，覆盖A89边套/B89中间套/C65中间套及左右镜像，原窗/2025公示/两轮综合标注三状态，共18SVG/18PNG/8页PDF/58成员ZIP。统一65-A/65-C，三类扩窗内侧均设900mm内衬墙；2026封窗A方案4、B/C方案2以社区汇总标明，最终范围、审批/竣工节点及A高度尺寸冲突保留待确认。B/C封窗不跨过中间外立面墙体。

新库58资源与本地逐项比对通过（文本统一换行），1280/390/320/740四视口各9组状态切换、镜像SVG/PNG下载、3组原件展开/页码与相互链接正常，无溢出/脚本错误/外部资源请求。旧窗改57资源、基础库46资源及分类/搜索/互链回归通过。本地8页PDF逐页目视、中文提取、18对SVG/PNG、原件哈希及ZIP成员通过。证据`validation/floor-plans-archive.json`、`floor-plans-local/public.json`、`floor-plans-window/base-library-local/public.json`。

源文件、三维布局/模型/门型/朝向与烘焙不改，`build_house.py`重构建后应用Git内容一致。公开桌面与390微信UA模拟219张烘焙、13PBR、屋顶0缺口、建筑快照、付款码和无外部请求通过；不是实机验证。公开main应用规范化SHA256 `4f882126f562574e4e668767047934ac247f632307d40d49fbc9353add63bcbe`与Pages装配一致，见`floor-plans-viewer-public.json`、`floor-plans-deployment.json`。本轮仅main，release仍`640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，feature仍`2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4`；后续证据提交不改变已验证资料与应用。

## 小区/街道地面深度争夺修复（2026-11-30）

功能提交[`e474524`](https://github.com/aimspike/HangZhouPHMT/commit/e47452499ae681053ae28513a09ef1e424453c31)已部署[main测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。道路纹理地面与旧2km底板原来只差5cm，24位深度缓冲和移动视角下已复现穿出。环境开启时停用旧底板，外围改为四块相邻环带，与680×520纹理区域共享边界；关闭环境或平面模式才恢复旧底板。没有改曝光、深度测试或用polygonOffset掩盖重叠。

公开HTML规范化SHA256 `f3cf3634e59d13031dcc2318652cd0e24b2fa1d23939eef521388884882dd232`与本地Pages装配一致。公开Chrome桌面、390手机微信UA、740缺ANGLE/HDR/depth回退与Windows WebKit四环境×36视角共144诊断帧，旧底板穿出像素均0。四楼号×三楼层共48组/6336覆盖采样，内部无重复覆盖和空洞；真实鼠标拖动昼夜、context开关和plan回退正常，无页面/Shader错误或外部依赖请求。模拟不能称真机验收。

[地面诊断与普通画面对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/ground-flicker.html)12图hash逐字节一致，1280/390各6组切换与链接通过。证据`ground-flicker-public.json`、`ground-flicker-report-public.json`和`ground-flicker-deployment.json`；诊断色只在测试中替换，不进产品。原建筑/太阳/固定烘焙保持，本地219图/13PBR/屋顶快照、5环境场景/画质回退/离线及Pages8项通过。仅增8三角形，纹理预算不变。

本轮仅推main。release仍`329dd4936346f0562dd56e68ef5e3d26cafbe48d`，正式HTML SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`，历史feature预览保留；后续证据提交不改已验应用。

## 小区、街道与天空远景 main 验证（2026-11-30）

功能提交[`05c61a4`](https://github.com/aimspike/HangZhouPHMT/commit/05c61a4291cf9a97cb10f514649f1f41371984c6)已部署[main看房](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。按G01关系概化四幢24层、中央场地和附属用房，结合N02/P01/E02接入42幢周边体量、路网/园林及连续昼夜天空远景；提供小区总览及1—4号楼西端定位切换。89-A楼号未确认，默认3号楼是标明的暂定定位。室内墙门、家具、太阳/曝光与原烘焙保持；不是360°实拍、逐栋竣工立面或真实日照分析。

公开HTML规范化SHA256 `7586c81ed649a599e1c20581fc7993e761f6939e9a953c3e3fc37b07bc6ea91c`与本地Pages装配一致。公开PC1440、手机390/320微信UA、740横屏缺ANGLE/HDR/depth扩展及Windows WebKit共5环境28张画布通过四时段、四楼号、1/24/18层、模式/环境/云开关、控件布局；219图/13PBR、屋顶0缺口及建筑快照一致，0本地写入、无页面/Shader错误或外部依赖请求。缺ANGLE合并几何回退正常。手机为模拟，真机尚待验收。

[实际网页环境展示](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/environment.html)24张WebGL图在公开页逐字节hash通过，1280/390宽各16种选择、图片及链接通过；阳台前后相机、方向、FOV与曝光相同，无后期调亮。证据`site-environment-public.json`、`site-environment-report-public.json`、`site-environment-deployment.json`。本地预算33996/19176三角形与72/18MiB环境纹理、反复切换内存稳定、灯控/旧楼层恢复/画质回退/离线及Pages8项通过见对应`site-environment-*`记录。详细来源与精度见[SITE_ENVIRONMENT.md](SITE_ENVIRONMENT.md)。

只推main；release仍`329dd4936346f0562dd56e68ef5e3d26cafbe48d`，正式HTML SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`，feature历史预览保持。后续证据提交不改应用、模型或烘焙。

## 官方24层资料整合 main 验证（2026-11-30）

功能提交[`391e07e`](https://github.com/aimspike/HangZhouPHMT/commit/391e07ede1e038bcc17648cf5d88cb2c1c50e7cd)已部署[main测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/)。G01官方竣工总平图（2026-10-28）中1—4号楼各标“砼24”，采用地上最高24层；平台21—25层保留为差异。透明楼栋默认26→24，新浏览楼层上限24，默认18层/3m保持；旧自定义楼层只读恢复，超24提示示意，保存/账号同步继续暂停。

公开HTML规范化SHA256 `9ac8c7dc6a50428fb183cd23ae592e78eb541f6001eeac3867c0e803456e1bf1`与本地Pages装配一致。公开桌面1280、390/320手机、740横屏、Windows WebKit共5环境通过默认/最高/首层、总层数不低于所在层、层高端点、环境地面偏移、整栋/平面/室内及昼夜；4组旧记录只读恢复，0写入，来源链接正确，无页面/Shader错误及外部依赖请求。219纹理、13PBR、屋顶0缺口和建筑快照一致。本地画质/HDR与depth缺失回退、带家具单HTML离线及8项Pages装配通过；手机/微信UA/WebKit均为模拟，非真机。

证据为`validation/building-height-public.json`、`building-height-deployment.json`；原件hash、四幢局部标注及平台差异见`building-height-sources.json`、`building-height-1/2/3/4.webp`。公开实际画布与界面截图在`work/building-height/public/`，原建筑、太阳与家具烘焙保持，无需重烘焙。

本轮仅推main。release仍`329dd4936346f0562dd56e68ef5e3d26cafbe48d`，正式HTML SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`，历史feature预览保持。后续证据提交不改变已验证应用与烘焙。

## 主次卧枕头稳定黑斑 main 修复（2026-11-26）

功能提交[`4b9896c`](https://github.com/aimspike/HangZhouPHMT/commit/4b9896cd69800c140aa656923f2b164661de73f1)已部署[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。四个枕头改为连续闭合布面/细缝边，取消部分埋入枕面的独立细管，手机保留同一表面；完整重新导出并烘焙124张固定照明/AO/反射。曝光、光源能量、太阳方向/时刻、建筑/门和219张回退纹理保持；其余18类模型逐项一致。VIS-05原前沿/角部成串黑点和锯齿暗线在同机位实际网页复核消除。

公开应用规范化SHA256 `6c173020dc023f3d9f151185e03c909ebac77961e8a918225e5b55cce210680c`与本地Pages装配一致。公开PC、390宽手机均衡、Windows WebKit在正午关灯/夜晚开灯，两卧室原机位/近景、2秒重复帧共48张采集通过；独立深度遮罩对真实PBR枕面测量与本地一致。手机极暗像素占比主卧1.116%→0.019%、次卧1.005%→0；阈值为枕面中位亮度35%，含真实接触阴影，不是精确缺陷数或照度。桌面剩余接触暗部没有声称全部为0。

[枕头实际网页前后报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/pillow-fix.html)99资源逐字节匹配，1280/390宽各48组切换、图片和链接通过。证据`validation/pillow-fix-public.json`、`pillow-surface-public.json`、`pillow-report-public.json`、`pillow-deployment.json`；本地64光照状态、850实体拓扑、家具门/通道、HDR/depth兼容、保存暂停与离线见对应pillow验证。手机/WebKit/微信UA为模拟，真机仍待验收。

本轮只推main。公开校验时release已由其他操作推进至`329dd4936346f0562dd56e68ef5e3d26cafbe48d`，正式HTML SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`，本轮保留它，未将枕头修复合入release。历史feature预览保持。后续证据提交不改已验应用和画面。

## v1.1 新视频、六宫格与release发布（2026-11-26）

用户在第三轮审计后明确要求重新录制视频、拍六宫格并正式发布。候选版本来自main的d1c85ee及本轮素材/文档，应用V16.2保持，正式标签v1.1。60秒新片、字幕、封面、1800×2400新六宫格与新版仓库首页随release发布；当前保存暂停和VIS-04/05明确保留。发布范围、已知问题与验证见[发布说明](RELEASE_V1_1.md)，素材入口为`/promo/`，main预览仍为`/preview/main/`。

## 主界面灯开关与时段默认灯状态 main 验证（2026-11-26）

提交[`84a30f4`](https://github.com/aimspike/HangZhouPHMT/commit/84a30f47f6ade2322c705d6a47b3dd8b2c22b33e)已部署[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。室内灯开关由设置移至室内主画面右侧，显示已开/已关；设置保留亮度。选择清晨、正午、黄昏时默认关灯，选择夜晚时强制开灯；之后仍可手动开关，换房间/模式保留本次选择。既有明确灯状态只读恢复，后续选择时段按新规则；保存与账号同步继续暂停。

公开应用规范化SHA256 `9a15da7d5b1f4c090d5a1dacf928f9543af99fec34d6a6f465a48f60449e938e`与本地Pages装配一致。公开PC、390/320竖屏、740×360横屏、Windows WebKit与缺HDR/depth扩展均通过实际控件、四时段默认、手动覆盖/再次选择重置、键盘、跨房间/模式保持、无遮挡/无溢出检查；旧清晨开灯/夜晚关灯记录只读恢复，后续选择夜晚强制开灯，无外部请求或脚本/Shader错误。219图、建筑快照与屋顶保持。

证据`validation/main-light-control-public.json`、`main-light-deployment.json`；本地64种固定照明、画质兼容、曝光、实际鼠标松手、保存暂停和离线回归见`main-light-*.json`与`surface-offline.json`。手机和微信UA为模拟。未改变光源能量、四时段曝光、太阳方向/时刻或烘焙，未重烘焙。

正式release保持`7b53b23568d18550822fbf98fb5f42e5cda60487`，HTML SHA256仍`5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`，历史feature保留。后续证据提交不改应用。

## 电脑鼠标松开闪光 main 修复（2026-11-26）

提交[`10e1b1d`](https://github.com/aimspike/HangZhouPHMT/commit/10e1b1d99e1fbfde0a1a9923433cf2b66295efb2)已部署至[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。将全局click事件的时段匹配限定为真正按钮，避免canvas拖动结束的click匹配body[data-time]，使静态光照回退、反射重载。四时段曝光、光源能量、太阳方向、模型与烘焙保持；保存/账号同步仍暂停。

公开应用规范化SHA256 `5164fa35ed648c32b5c0163eb87c888fdc40f074f3c532e1c324fbb4f0de52cf`与本地Pages装配一致；公开Chrome实际鼠标按下/拖动/松开16组、758帧保持静态照明/合成次数/缓存版本/曝光/机位，真正的时段、灯与门更新正常。公开PC、390宽手机、旧游客/旧账号模拟记录和Windows WebKit的启动、219图/屋顶、只读恢复、无写入/云请求及隔离通过。

[逐帧前后报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/mouse-release.html)34资源逐字节匹配，1280/390宽各4组状态切换和图片通过。证据`validation/mouse-release-public.json`、`mouse-release-storage-public.json`、`mouse-release-report-public.json`、`mouse-release-deployment.json`；本地80组3342帧详见`mouse-release-after.json`。浏览器/触屏/微信UA模拟不能称为真机验证。

正式release保持`7b53b23568d18550822fbf98fb5f42e5cda60487`，HTML SHA256仍`5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`，feature历史预览保留。后续证据提交不改变已验应用与画面。

## 白天天光、四时段曝光和漫游高度 main 验证（2026-11-26）

功能提交[`5f3c374`](https://github.com/aimspike/HangZhouPHMT/commit/5f3c374)和报告hash修正[`87c823b`](https://github.com/aimspike/HangZhouPHMT/commit/87c823b)已部署至[main家装A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。仅室内增强自然光：清晨日光/天光1.18/1.30、正午1.35/1.65、黄昏1.10/1.20；四时段固定曝光分别1.00/0.92/1.04/0.86，灯具能量基准50%。太阳方向/参考时刻/光斑位置按用户复核保持。镜头高度可调1.0–1.8米，默认1.5米；保存与账号同步继续暂停。

公开HTML规范化SHA256 `17e328adf3044d722fb5a2233a5e4a36febb1e4e2abaca49f2679d2e466fd59b`，与Pages装配后的本地应用一致。公开PC/手机光源独立控制、四时段固定曝光、旧烘焙回退及镜头高度端点/房间和模式保持通过；Chrome桌面、手机模拟、缺HDR/depth扩展与Windows WebKit的1152帧关灯/转向/跨房间检查无旧状态反射、灯能量或曝光跳变。证据`validation/daylight-controls-public.json`、`lighting-transitions-public.json`与`daylight-deployment.json`。

[实际网页对比报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/daylight-strength.html)184个资源逐字节匹配；1280/390宽各80种前后组合、24种曝光对比和内部链接通过，无横向溢出，证据`validation/daylight-report-public.json`。报告含本轮前后、单独曝光校准及关灯逐帧曲线，图片没有后期调亮。手机/微信UA与Windows WebKit均为模拟。

release仍`7b53b23568d18550822fbf98fb5f42e5cda60487`，正式HTML SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`；feature历史预览保持。本次只推main，后续证据提交不改变已验应用、烘焙和画面。

## 室内灯光与曝光对比 main 验证（2026-11-26）

对比报告提交[`c3415f5`](https://github.com/aimspike/HangZhouPHMT/commit/c3415f50d757846cb59db4957a410135551c4ec1)已部署。[亮度对比页](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/brightness-comparison.html)的70张实际WebGL原图与4张并排总览全部逐字节匹配本地；1280/390宽各56组比较、滑块、5档原图、总览/证据链接与无横向溢出检查通过。见brightness-public-assets.json、brightness-report-public.json。

本轮仅测试灯光70%/50%与相对曝光80%/65%，保留100%基线；建议优先灯光50%、原曝光，由用户看图选择，当前默认参数保持。主应用HTML/烘焙/模型未修改，公开应用规范化SHA256仍`b3483ec26903532a57c9ae453dd51fc3027138777a9aaafd56238a8ae5dcc76c`；release仍7b53b23、原HTML哈希保持。部署记录见brightness-deployment.json。后续证据提交不改变已测图像/应用。


## Cycles固定光照烘焙 main 验证（2026-11-25）

功能提交[`83f8ad1`](https://github.com/aimspike/HangZhouPHMT/commit/83f8ad1ae67e14466b419bc04abdecfc4e9a4d83)已部署至[main测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。实际公开HTML与本地/Git装配一致，规范化SHA256 `b3483ec26903532a57c9ae453dd51fc3027138777a9aaafd56238a8ae5dcc76c`。

公开Chrome桌面、手机微信UA、缺HDR/depth扩展、Windows WebKit四类环境各16种固定状态全部通过；新照明/反射实际启用、亮度响应、原219烘焙完整、快照和屋顶保持、改门/材质/天花板回退、设置保存、横竖屏通过，无脚本/shader错误或外部依赖请求。磁盘单HTML的带家具静态光照/反射也已通过。

[48对实际网页前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/static-lighting.html)的96张图、桌面/手机布局、48种画面切换、滑块与8个内部链接在公开页通过。证据：`validation/static-public.json`、`static-report-public.json`、`static-deployment.json`；手机均为模拟，非物理手机微信验收。

正式release仍为7b53b23，原HTML SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`；历史feature保留。本次只推main，后续证据提交不改变已验证的应用、资产或画面。


## 家具装配与阳台洗漱角 main 验证（2026-11-25）

功能提交 [`78fc9f1`](https://github.com/aimspike/HangZhouPHMT/commit/78fc9f17eb4debe322d17092012ccf392af8b99e) 已部署至 [main 家装 A](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。修复全库装配连接、按实际尺寸贴墙落地，重建小米造型参考的洗烘高柜并增加旁侧台盆/镜柜收纳；8块窗玻璃增加低强度环境反射。

公开HTML与Git装配结果一致，规范化SHA256 `62316cff0d579aedcc5f010e295f985341aefdb7889f981eaff7c443c5a2e2b8`。PC Chrome、Android微信UA与Windows WebKit iPhone微信UA的18模型 / 13PBR / 219烘焙、屋顶覆盖、设置隔离、四项本机检测和离线带家具单HTML通过；专项确认46项贴墙/支承、8组配件支承、两柜接缝/阳台通行、玻璃反射贡献及建筑快照一致。无脚本 / shader错误或外部依赖请求。

[家具 / 阳台 / 玻璃前后对比页](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/compact.html) 的24对实际昼夜截图、48张图片、桌面/手机布局、滑块和9个内部链接均通过公开检查。证据：`validation/compact-public.json`、`compact-public-details.json`、`compact-report-public.json`、`compact-deployment.json`。手机均为模拟，未追加真机结论。

正式release仍为 `7b53b23`，HTML SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`；feature预览也保留。本轮只推送main；随后证据提交不改变已验证应用、模型和报告画面。


## 入户门与家装细节 main 验证（2026-11-25）

功能提交 [`2b88ec7`](https://github.com/aimspike/HangZhouPHMT/commit/2b88ec7606fe6eee0beea8d38c86a95273c7d717) 已部署至 [main 测试页](https://aimspike.github.io/HangZhouPHMT/preview/main/?decor=a)。修正入户门框装配、米白哑光冰箱、吊柜嵌入式油烟机和双层厚壳窗帘。公开 HTML 与 Git 装配结果逐字节一致，SHA256 `167f3aadca6ef0af3e63ded8ac27c28f38d2e3ac7bcce7498a1573cbdab237e7`。

公网 PC Chrome、Android 微信 UA 模拟、Windows WebKit iPhone 微信 UA：16模型 / 13PBR / 219烘焙、屋顶覆盖、设置隔离、本机检测和离线单 HTML 通过；专项复核门套 / 门扇25步无墙相交、完整原门洞闭合、全部门型 / 家具净空、米白材质反射限值、窗帘闭合网格 / 离地及门设置保存通过。零脚本 / shader 错误或外部依赖请求。证据：`validation/room-refinements-public.json`、`room-refinements-public-details.json`。

[四项修正前后对比报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/room-refinements.html) 的24对真实网页昼夜截图、48张图片、桌面 / 手机排版和滑块在公网通过，见 `room-refinements-report-public.json`。手机均为模拟，没有追加真机结果。

正式 release `7b53b23` 的 HTML SHA256 仍为 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`；历史 feature 预览也与原提交匹配。本次只更新 main，后续证据提交不改变已测应用和报告内容。

## 阳台顶板与顶灯 main 测试（2026-11-25）

功能提交 [`79b8016`](https://github.com/aimspike/HangZhouPHMT/commit/79b8016b9f8aa0514884ddde1ed79a870a75d659) 已推送，公开 [main 预览](https://aimspike.github.io/HangZhouPHMT/preview/main/) 的提交号及 HTML 与本次构建一致，规范化 SHA256 为 `ae2439f11f2bf2668cf243496fe2e0b5cfdd24c20111cebbf61faffcd22db15f`。阳台连续顶板、吸顶灯、烘焙及天花板材质设置已更新。

公开 Windows Chrome 1280×900、微信 UA / 触屏模拟 390×844 和 740×360：219/219 贴图、屋顶无缺口、夜间开关 / 调光、天花板显示 / 材质保存、毛坯与 A 方案、门及家具净空、旋转通过；无脚本 / shader 错误或额外资源请求。独立 file 单 HTML 启动也通过。证据见 `validation/balcony-public-validation.json`、`balcony-deployment.json` 和 `balcony-offline.json`，手机结果均为模拟。

正式根入口仍使用 release `7b53b23`，HTML SHA256 保持 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`；独立家装重建 feature 预览仍保留。本次不推进 release。后续验证文档提交不改变已测应用 HTML。

## Feature 分支独立预览（2026-11-25）

`feature/render-quality` 的画质开发页使用 `/preview/render-quality/`，报告位于其下 `quality-report/`。工作流同时检出 release、main 和存在时的该 feature 分支，组合部署三个入口；正式根页面仍逐字节取自 release，main 预览仍取自 main。

画质功能无需合入 main 即可供评审。main 只先接入分支预览的部署脚本、工作流与隔离测试，后续任一入口更新时都保留 feature 预览。feature 使用 `house89a.preview.render-quality.settings.v1.` 命名空间与 noindex 标记，和 main、正式版设置分别保存。每个入口的 `deployment.json` 可核对分支及完整提交号。

`github-pages` environment 的部署分支规则需要允许精确的 `feature/render-quality`；不扩大为任意分支。若该 feature 分支尚不存在，则只部署原有两个入口。发布验证运行 `python -m unittest discover -s validation -p test_pages_assembly.py -v`，含 feature 隔离、非法路径与提交号拒绝检查。

- 仓库：https://github.com/aimspike/HangZhouPHMT
- 展示：https://aimspike.github.io/HangZhouPHMT/
- GitHub Pages：GitHub Actions 合并部署，根目录使用 `release:/docs`，开发测试使用 `main:/docs`，HTTPS。
- main 测试：https://aimspike.github.io/HangZhouPHMT/preview/main/
- 最终网页：docs/index.html，自包含单HTML。
- 本地目录：以当前工作区为准，当前为 C:/PHMT；下方 D 盘记录为历史迁移信息。
- Codex后端项目：HangZhouPHMT，ID 01a1ee9e-8fab-7002-b448-acab7a96ec2a，root已更新为D盘。桌面侧栏需在“添加项目”选择此目录。
- 完整本地会话快照与旧工作区归档位于.local/，Git忽略。C盘仅保留位置说明。
- 最近公网验证记录：validation/public-deployment.json。V10已在桌面与手机模拟中检查，发布后再次检查。
- V11完成照片、矢量图和网页复核，承重墙标记、吊轨推拉门及窄边全包平开门框；本地验证见validation/v11-*.json。

## 分支与发布流程

2026-11-24 起采用以下规则，覆盖下方历史记录中的 `main:/docs` 直接发布方式：

- `main`：默认开发分支，功能修改、验证后提交推送，自动更新 `/preview/main/`。
- `release`：正式发布分支，正式分享链接始终为站点根目录。初始化时使用当前已发布的 `main` 版本；后续仅在用户要求正式发布、测试完成后更新。
- `.github/workflows/pages.yml` 在任一分支 push 或手动运行时，分别检出最新 `release` 与 `main`，由 `scripts/assemble_pages.py` 合成同一个 Pages artifact。正式 HTML 和静态资源逐字节取自 `release/docs`，没有 release 构建时直接失败，不能退回发布 main。
- 测试 HTML 标题带 `[main 测试]`，添加搜索引擎 noindex 标记，并使用独立设置命名空间，避免同域 localStorage 覆盖正式版个人设置或复用正式版云登录。每个入口下的 `deployment.json` 记录对应分支与提交 SHA。
- Pages 的发布方式应设置为 **GitHub Actions**；`github-pages` environment 允许 `main` 与 `release` 部署。工作流串行部署，每次重新组合两条分支，防止更新一个入口时删除另一个入口。

开发：在干净的 `main` 上先 `git pull --ff-only`，修改源码并构建、验证、提交，然后 `git push origin main`，检查 Actions 和测试链接。正式网址的 viewer 保持 release 版本。

用户确认发布后，在干净工作区执行：

```sh
git fetch origin
git switch release
git pull --ff-only
git merge --ff-only origin/main
git push origin release
git switch main
```

首次在其他机器检出 release 可使用 `git switch --track origin/release`。若无法快进，先检查分叉与已有工作，不自动重写历史或强推。正式修复应先进入 main 并测试，再推进 release，避免两条分支产生独立提交。推送后须确认工作流成功、两个 `deployment.json` 与预期 SHA 相符，并检查正式页面实际内容。

### 双分支首次发布已验证（2026-11-24）

初始化提交 `102bb16` 已推送 main 与 release，Pages API 确认 `build_type=workflow`、正式来源 `release:/docs`，github-pages 环境允许两条分支部署。[首次手动部署](https://github.com/aimspike/HangZhouPHMT/actions/runs/45340147536)成功。

正式根入口与 main 测试入口均返回200，`deployment.json` 与分支 SHA 一致；正式 HTML 与 release 中的文件逐字节一致（SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9`），测试 HTML 有独立标题和设置命名空间。两边 SVG/PDF 与30秒宣传视频均与对应分支逐字节一致。Chromium 390×844 手机尺寸下两个入口启动、219张贴图、无页面错误或额外资源请求；测试版设置操作不改变正式版 localStorage。此为浏览器模拟，不代表真机微信验证。证据见 `validation/branch-pages-public.json`。

## V10公网验证完成

功能提交`4e29b49`已由GitHub Pages成功构建。实际公开地址返回200，SVG/PDF平面图也返回200。手机390×844微信UA模拟中V10启动正常、219/219贴图，四时段切换、天光滑块正常，无脚本/Shader错误和外部资源依赖。真机微信尚未测试。记录见validation/public-deployment.json。

## V11公网验证完成

功能提交`33626d8`已成功发布。HTML、SVG、PDF均返回200；Git将本地CRLF换行为LF；统一换行后公网HTML的SHA256与本地构建一致。390×844 iPhone微信UA模拟启动正常，219/219贴图、23段承重标记、吊轨推拉与40 mm窄边全包门框均为新版本，默认设置关闭、无溢出及脚本错误。记录见validation/public-deployment.json，截图v11-public-mobile.png。仍未使用真机微信测试。


## V12公网验证完成

功能提交`864e998`已由GitHub Pages成功构建。HTML、SVG、PDF返回200；统一CRLF/LF后公网HTML与本地SHA256一致。390×844 Android微信UA模拟，219/219贴图、11处直角补角、设置面板默认收起，无溢出、JS/Shader错误或外部资源请求；GPU路径追踪240×519、64采样模式可切换。云配置仍为空，本地自动保存已启用。公网证据见`validation/public-deployment.json`和`v12-public-mobile.png`。路径追踪精细/CPU回退、全屋材质、模拟账号冲突等验证见`v12-browser-validation.json`。仍未真机微信测试。


## V12.1路径追踪回退已发布

用户要求移除路径追踪并评估替代方案。功能提交`e241113`已由Pages成功构建，公开HTML返回200且统一换行后与本地构建完全一致。390×844 Android微信UA模拟：版本12.1、219/219烘焙图、无路径追踪入口/设置/诊断、无溢出或脚本错误、设置面板默认收起。全屋材质、本地保存、云接入准备、11处直角补角均保留；相关源码和烘焙/几何数据及图纸哈希与回退前一致。旧设置中路径追踪键可忽略。记录见`validation/v12-1-rollback-validation.json`与`validation/public-deployment.json`，截图`v12-1-public-mobile.png`。替代方案仅完成评估，见`context/LIGHTING_OPTIONS.md`，本轮未启用新照明。真机微信尚未测试。


## 2026-11-19 重命名

本地目录改为`D:/HangZhouPHMT`，GitHub仓库改为`aimspike/HangZhouPHMT`，仓库ID仍为1462767122。origin使用`https://github.com/aimspike/HangZhouPHMT.git`；Pages仍从`main:/docs`发布，新展示地址为`https://aimspike.github.io/HangZhouPHMT/`。云服务部署说明的Site URL已更新。旧仓库链接可能由GitHub重定向，分享网页应使用新的Pages链接。

新Pages地址实测返回200，公开HTML与本地构建统一换行后SHA256一致。390×844微信UA模拟正常启动、219/219图、设置默认关闭、无溢出和脚本错误。完整重命名及校验记录见`validation/repository-rename.json`；历史页面内容和功能未变。

## 2026-11-19 项目首页与邻居支持

README改为“杭州·璞荟铭庭”，小区资料、来源与差异记录在`references/phmt/`，公开赞赏码为`assets/wechat-appreciation.png`处理图。原首页工程说明迁至`context/DEVELOPMENT.md`。

展示页增加GitHub项目入口和前台浏览一分钟后单次可关闭的赞赏/Star弹窗；PNG与脚本构建内嵌，仍只需`docs/index.html`。本地六尺寸、三模式和定时/后台/关闭交互验证通过，见`validation/public-home-browser.json`、`public-home-prompt-edges.json`和截图。仅Chromium模拟，微信真机及扫码未测试。按既有`main:/docs`流程提交推送，无需变更Pages配置。

## V13 家装预设 A 已发布

功能提交 `07396d9` 已由 GitHub Pages 成功构建。公开 `?decor=a` 返回 200；HTML 统一换行后的 SHA256 为 `7bc8be14a5e50635e33d8945fdd6db40a4cef7b6a832787fc56139094720a5e4`，与本地构建一致。

390×844 Android 微信 UA 模拟：V13、方案 A 自动启用、219/219 贴图、设置默认关闭、无溢出、JS/Shader 错误或外部依赖请求；可切回原有方案，参考图与截图预览正常。另直接打开磁盘上的单 HTML，方案 A 与全部烘焙图正常，云配置仍为空。记录为 `validation/decor-a-public.json`，截图为 `decor-a-public-mobile.png`。仍未测试微信真机。

9 张分类原图在 `references/interior/preset-a/`；8 张实际场景 PNG、总览和相机数据在 `assets/interior/preset-a/`，已随功能提交推送。建筑几何、平面图、原有日光数据未变；具体局部填光和房间定位限制见方案说明。

## V13.1 布局、毛坯与新默认已发布

功能提交 `3aaa4cb` 修正 A 客厅为北侧电视/南侧沙发、床头与衣柜贴墙、家具细节及毛坯方案，并将阳台西侧改为全高实墙后重烘焙。随后 `ae4d030` 将默认时段设为夜晚，7扇入户/房间门默认平开；四扇房门仍可选吊轨推拉，个人已保存的选择继续恢复。SVG/PDF/PNG门符号与网页默认同步。

GitHub Pages 已成功构建 `ae4d030`。2026-11-19 公网 `?decor=a` 返回200，规范化HTML SHA256为 `22f6698f17c6a53e4425dc918a0375bf3f9ca559fea1f532ec49ec97122fc9cd`，与本地一致；SVG/PDF也返回200且内容一致。390×844 Android微信UA模拟：V13.1、night、7门hinged、219/219贴图、默认设置收起，无溢出/JS/Shader错误或额外资源请求；A/bare切换、9图相册和截图预览通过。磁盘单HTML启动正常，阳台西墙2.96m全高且非guard，云配置仍为空。

本地完整检查见 `validation/decor-a-validation.json`：几何133mesh/roof130一致、屋顶0缺口、家具及全部可选门型无碰撞；毛坯无家具、独立材质保存/迁移、默认夜晚/平开和个人覆盖选择刷新通过；320×740、390×844、740×360、568×320及旋转模拟通过。9张更新场景截图在 `assets/interior/preset-a/`，9张用户JPG字节保持。公网记录为 `validation/decor-a-public.json`，截图为 `decor-a-public-mobile.png`。仍未测试手机微信真机。

### 后续布局与装修面板精简已发布

功能提交 `96e21b9` 已由Pages成功构建：主卧床头朝西贴西墙，床头柜/挂画/地毯同步；阳台东墙改为0.18m厚、2.96m高实墙，与原东墙端接齐，东西侧均不按guard压低。全量重算73张灯光与早中晚太阳/天光，建筑仍133mesh/roof130/219图。装修面板移除参考图、保存效果图快捷按钮与视角选择，相册及9张内嵌预览同步移除，单HTML约3.01MB。原图留在仓库，右上角通用相机、原有房间选择保留。

公网2026-11-19验证：HTML/SVG/PDF均200且内容与本地一致；HTML规范化SHA256为 `6b4326a0b87173ca8099b4845b860cdc50453d7f230a7a4948c21a4c404b35ab`。390×844微信UA下验证west床头/贴墙误差<1mm、东西三段全高实墙、移除控件无DOM/内嵌数据、A/bare切换与通用截图通过，night/7门hinged/219图默认保持，无JS/Shader错误或额外请求；磁盘单HTML通过。本地四尺寸横竖屏、门/家具/屋顶、材质保存/迁移及赞赏后台计时回归均通过。最新记录在 `validation/decor-a-public.json`、`decor-a-validation.json`、`public-home-prompt-edges.json`；未进行真机微信测试。

## V14 渲染品质、三面置物架与洗烘朝向已发布

功能提交 `b4f9d2d` 已由GitHub Pages成功构建。公网检查时间 `2026-11-19T13:54:03.733Z`，HTML/SVG/PDF均200；规范化HTML SHA256 `8d8962d6c0e6938c7f443e6d304db5fd407f7ca14494b664eeeae79e1195b876` 与本地一致。单HTML大小3,024,978字节，仍自包含、WebGL1，无新增外部请求。

新增按房间缓存的实际场景反射/PMREM、接触遮蔽与过滤、线性PBR材质校准和住宅环境细节；设置提供自动/精细/均衡/轻量，手机自动均衡。未恢复路径追踪。A储物间沿北、东、南三墙六层架，348架体部件并避门；洗烘柜背贴东墙、正面朝西。建筑133mesh/roof130/219图与原快照完全一致。

桌面4时段、画质/保存、房门反射更新、390微信UA、740横屏缺depth/half-float扩展回退测试通过，证据`validation/v14-render-quality.json`。完整家具回归含320×740/390×844/740×360/568×320、旋转、贴墙/通道/25步全门型净空/闭合/屋顶/材质保存与旧JSON迁移，均通过。9张原JPG字节/SHA不变，9张WebGL图与新细节图已更新。

公网390×844微信UA：V14/night/7门hinged/219图，反射采样成功、均衡档，无JS/Shader错误、额外请求或溢出；A/bare、精简装修UI和通用截图通过。磁盘file单HTML启动、SVG/PDF内容一致。公网证据为`validation/decor-a-public.json`。尚未进行微信真机测试，反射和屏幕遮蔽为实时近似，家具未纳入完整GI。

## V14.1 手机阴影条纹修复已发布

2026-11-23，功能提交 `c6efa6d` 已推送至 `main`。公开 `?release=14.1` 返回200，HTML规范化SHA256为 `82b54b659f05575a216c77a4bbc86ee604a895767b55452d2f34867359dce56f`，与本地构建完全一致。GitHub公开构建API返回403速率限制；发布确认以实际公网HTML逐字节规范化比对及浏览器启动为依据。

AO增加接收平面判定、16位深度误差偏置与更稳定的法线，消除平面自遮挡形成的条纹。页面标题和诊断版本同步为V14.1。建筑、门洞和219张烘焙图不变，无需重烘焙。

本地验证含18组平面、2组凸块接触阴影、390竖屏/740横屏毛坯、A方案、三视图、移动、屋顶开关、昼夜与画质保存、缺扩展回退、几何快照相等和屋顶0缺口。证据为 `contact-occlusion.json`、`mobile-shadow.json`、`mobile-shadow-render-quality.json` 及 `mobile-shadow-*.png`；公网和独立单HTML的手机微信UA验证见 `mobile-shadow-public.json`。均为Chromium模拟，未进行真机iPhone/微信核验。

## V14.2 手机兼容阴影与本机检测已发布

2026-11-24，功能提交 `18ddb4f` 已推送至main，含先行的项目指引提交 `01c8e79`。公开HTML返回200，规范化SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9` 与本地完全一致。构建API仍返回403公开速率限制，以实际公开内容比对和浏览器结果确认已发布。

手机/触屏/微信在所有画质档使用兼容烘焙阴影与房间反射，不创建屏幕AO深度附件，不编译深度合成路径。桌面深度sampler显式highp。`?release=14.2&verify=mobile` 为实际浏览器本地检测入口；四项自动渲染检查和人工条纹判断分开记录，不上传、不覆盖个人设置、不连接云账号。

公开检测链接在Chromium和Windows WebKit的390×844 iPhone/微信UA环境中完成四项渲染：219图、无AO深度附件、几何快照一致、屋顶0缺口，无JS/Shader错误或额外请求，见 `validation/v142-public.json`。这些仍为模拟，报告人工字段为`unconfirmed`、总结果`awaiting-visual-check`。本地精度复现和画质/存储/缺扩展测试见 `v142-depth-sampling.json`、`v142-mobile-compatibility.json`、`v142-render-quality.json`。

未连接到可调试手机，电脑微信窗口授权超时。已提供检测链接和 `context/MOBILE_VERIFICATION.md` 的操作步骤，等待实际手机微信与系统浏览器返回目视报告；尚不能记录真机通过。


## 2026-11-25 · V16.1 接缝修复 feature 预览

`8d3f565` 推送 `feature/render-quality`，Pages 工作流 [45552682482](https://github.com/aimspike/HangZhouPHMT/actions/runs/45552682482) 成功。独立测试入口 [V16.1 家装 A](https://aimspike.github.io/HangZhouPHMT/preview/render-quality/?decor=a)，[PC报告](https://aimspike.github.io/HangZhouPHMT/preview/render-quality/quality-report/#pc) / [手机报告](https://aimspike.github.io/HangZhouPHMT/preview/render-quality/quality-report/#mobile)。

发布 HTML SHA256 `bc53f107648eb4080752f3d937b5d7659c1b8dfba828cce7e5b7a6c76d89d6b9`，与 Git 装配一致。PC/手机Chrome、Windows WebKit微信UA、13张PBR、219烘焙、设备检测、设置隔离及单HTML离线通过，报告10对接缝近检/12对房间画面/4张离线棚拍正常。证据见 `validation/rebuild-public.json`；后续仅证据提交保持同一应用内容。

本任务未推进 main/release。验收时独立 main 为 `a2a50d6`，release 为 `7b53b23`，各入口与对应Git一致；手机为自动化模拟，未声明真机微信通过。


## V16.2 主干合并（2026-11-25）

用户要求 `feature/render-quality` 合入main，后续在主干开发。以main `a2a50d6` 与feature `7bdea26` 建立真实merge提交，不改写历史。保留阳台顶板、顶灯和219张新烘焙，接入V16.1重建资产；主模板、生成HTML和文档冲突已组合解决。main新入口 /preview/main/?decor=a，PC/手机报告 /preview/main/quality-report/；feature历史预览与release独立保留。正式发布仍需用户另行要求。

本地验证见 validation/merge-source-integrity.json、merge-visual.json、merge-balcony-validation.json 与 rebuild-*.json，主干合并提交 `50dc9b1` 已推送，Pages工作流 [45561896113](https://github.com/aimspike/HangZhouPHMT/actions/runs/45561896113) 成功。公开main HTML SHA256 `ed37ce230e7b2a95d5fdfe0c8c2b64730ea81262486e20c58b304f44f926e661`，与Git装配一致。PC Chrome、手机微信UA、WebKit、219烘焙/13PBR、设备检测、设置隔离与磁盘单HTML通过；公网阳台开关/调光/材质保存/旋转及报告12对合并对比/10对接缝近检/4张阳台图通过。release `7b53b23` 和feature `7bdea26` 内容分别匹配其Git，未修改。后续证据提交不改变已验证应用。


## 2026-11-26 · 稳定墙顶与陶瓷曲面修复
修复提交 `ca184640cfedf10ebca26a2f8e0625a508aa0651` 已推送并部署。公开main HTML SHA256 `db9bd657259dc26d67523c768b1d98f10fcaad429005296b0dcf1289db8585cd` 与本地按Pages标题/设置命名空间转换后的内容一致。公开Chrome桌面/手机微信UA20机位、static 16位/反射加载及报告两宽度各20比较通过，43张图片逐字节一致，2份JSON按Git LF换行规范一致；无脚本/Shader错误或外部依赖请求。见 `validation/surface-public.json`、`surface-report-public.json`、`surface-public-assets.json`、`surface-deployment.json`。正式release仍7b53b23，HTML hash仍5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9。后续证据提交不改变已验证应用与图片。


## 2026-11-26 · 过曝校正与共面接头修复
功能提交 `32a37de28fff38e2186aba28621386e8b461d613` 已部署main；公开HTML SHA256 `7dc5e1967b803f86318e2b15700e7bdf842117dc7fd9847e0595a11a4bb2fec1` 与本地Pages转换内容一致。公开桌面/手机48实际机位、灯光基准/曝光校正、180%保存刷新、关灯/顶面回退及报告两宽度各48正常比较/24诊断机位均通过，无脚本/Shader错误或外部依赖。147张图片逐字节一致，4份JSON按Git LF规则一致。首次公共CDN一文件503和大HTML30秒下载超时，降低并发/延长下载时限后检查完成；单HTML约40MB的加载成本仍存在。见`validation/exposure-overlap-public.json`、`exposure-calibration-public.json`、`exposure-report-public.json`、`exposure-public-assets.json`、`exposure-deployment.json`。release与feature保持，后续证据提交不改应用。

任务期间已有复审提交420dba8进入同一main历史，已完整保留。其VIS-01对应的默认过亮已在32a37de实际校正；VIS-04原自定义门状态回退按既有约定保持。VIS-05枕头前沿/角部黑斑在新版本正午关灯近景仍可复现：关闭反射后保留，暂时统一家具顶点照明后消失，说明应继续检查烘焙顶点照明/AO与近接缝采样，不能将其标为本轮Z-fighting修复完成。诊断原图在work/exposure-overlap/pillow-*.png，未处理最终截图。本轮未修改床品几何/材质，T01与真机整体验收继续保持进行中。

## 2026-11-26 · 家具贴墙与床头柜朝向

`40d146239431050a44bd3f3d3dfbed2f6b9231ce` 已推送并部署main。公开HTML SHA256 `0b40090f7d73567514799310289fb0f1a0d196b18ce07b7681226306d89a301f` 与Pages装配后的本地内容一致。公开桌面/手机三处昼夜画布、次卧两面实际柜板射线、书房平开/推拉的实际家具避让与刷新保存检查通过，报告全部资源按二进制或LF规范与本地一致。证据为validation/furniture-placement-public.json、furniture-placement-public-assets.json和furniture-placement-deployment.json。release仍7b53b23，内容哈希5057ce9c…，未正式发布。


## 2026-11-26 · 卫浴重做与厨房水槽齐平公开验证

功能提交 `db310ade97490b4c81dde927ca49dac5fe14ff97` 已部署main。公开HTML SHA256 `f9b540870066846bf9fb7e77c2b9dcf90a7a15c0718dc5ab80f45bda0555b89d` 与本地Pages装配内容一致；原始构建为42,106,390字节、SHA256 `4fe7490253a0b21b385cce8ef38b680ff89bf47ef125b835c2b6fd7bff2faaba`。

公开PC/手机共24实际机位检查通过：盆沿/北台面/右台面高度差均0，盆/出口中心误差小于0.1mm，淋浴底盘169个顶面位置与实际中心照明、玻璃透明/深度设置和门净空正常；电视柜贴墙、次卧衣柜两墙接触及主卧床头柜east朝向保留。报告1280/390宽各24组切换、图片和链接正常，50张图片逐字节一致，HTML/JSON按Git LF规范一致，共52资源。证据`validation/bathroom-public.json`、`bathroom-report-public.json`、`bathroom-rebuild-public-assets.json`与`bathroom-deployment.json`。后续证据提交不改变已验证应用和图像。

release仍`7b53b23568d18550822fbf98fb5f42e5cda60487`，正式HTML哈希仍5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9，feature历史预览保持。没有正式发布；手机为浏览器/微信UA模拟，未真机验收。单HTML约42MB的首次加载成本仍存在，VIS-05枕头黑斑不在本次修复范围。


## 2026-11-26 · 保存与账号同步暂停公开验证

功能提交`f514f641a1fbbe2872422de0739065a5eaa35469`已部署main。公开HTML SHA256 `1872aaec31139b5e939ec039268e13e5d0d292b9c2a7c6c66840b692ccea8f32`与Pages转换后的本地内容一致；原始规范化HTML hash为4685302864d7ed6efe6caeb604d50f5f3f976107326b754b9cd023dbc0dc24ff，逻辑UTF-8构建42,104,622字节。

公开Chrome桌面、手机微信UA、旧游客/旧账号模拟记录与Windows WebKit均通过：入口完全移除，显示本次浏览说明；原记录只读恢复，新灯强/画质/时段修改和online/focus/pagehide事件不写入、不联网，刷新恢复原记录，三视图/屋顶/建筑快照/手机旋转及通用截图正常。无JS/Shader错误或外部资源请求。证据`validation/storage-suspended-public.json`、`storage-suspended-deployment.json`；只使用隔离的模拟缓存，未接触用户实际账号。后续证据提交不改应用。

T06为待开始，保存/账号同步重新设计与恢复需用户新要求。release仍7b53b23568d18550822fbf98fb5f42e5cda60487，正式HTML hash5057ce9c…，feature历史预览保持。未正式发布，手机为模拟。


## 2026-12-01 · 自适应曝光、天空与照明接缝

功能提交`4ba5c3f503e1970976fa7f139a1157dd2ba6638f`已部署main。公开HTML规范化SHA256 `9cc655d40b59fa47975058a3344947d0dfd17e866db5bc2f1194b28eb3a00f8f`与本地Pages装配一致（46,700,148字节）。公开Chrome桌面/手机16灯态、卧室/客厅切换、鼠标拖放/缓存、逐帧EV、三模式/旋转、219图/13PBR/0写入/0外部请求通过；公开对比页1280/390各102组及208资源按二进制或LF规则匹配。证据`adaptive-exposure-public-pc/mobile.json`、`atmosphere-report-public.json`、`atmosphere-deployment.json`。release仍640878b、正式HTML哈希3e0c591f…，feature仍2bbbfe1、HTML哈希bc53f107…，均逐字节匹配对应Git，未正式发布。后续证据提交不改变已验应用、烘焙或画布；真机微信未验证。


## 2026-12-01 · 89A默认1栋1801与楼层界面精简

功能提交`8582e171bca17e0df929c2996855ecb67f3cfee4`已部署main。公开HTML规范化SHA256 `bdc1ba19e4cb47f6733fbf22ebbe72878e546e06e205f7e2fbdcf6c80f4c4b0a`与本地Pages装配一致。公开桌面/手机验证默认1栋1801、四栋切换/楼层端点/总层数固定、删除层高/总层数/资料/旧越界提示、4组历史记录只读恢复、building链接及非法回退、12层替身配置、219图/13PBR/屋顶0缺口/0写入/0外部请求通过，见`residence-controls-public.json`与`residence-deployment.json`。release640878b及feature2bbbfe1与对应Git内容一致、保持未发布。证据提交不改变已验应用，手机/微信UA仍为模拟。


## 2026-12-02 · 三户型启动与效果审计公开验收

功能与报告提交`51a20cb336c1cfa3f1f33d849d4e8a74bd6a886b`已部署main。三套公开HTML与Pages装配结果逐字节一致，SHA256分别为A`cf8d241ce8d203ec3bbb921a31ca4f5919f63ccc34e74182a241316631600f5f`、B`45ca9768be7aafc16c6cc2529dad0f26c1db676579eae9aa284c02090e4297d4`、C`4d5fd7fa78e2db98199a47fde9674987438292dedee44bb7f211dbfd99fb7332`。公开PC/390手机模拟六页48灯态、18个曝光稳定机位、完整纹理/屋顶/门/家具/建筑快照/0写入/0外部请求通过；原in-app东边套标签页实际reload后，三维与室内正常。

[完整效果报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/audit-20261201/)含236张实际画布及10组前后比较，公开四宽度各60筛选组/236图片、250资源逐字节匹配与链接检查通过。单图CDN503有限重试后恢复；Actions API403限流，以实际部署内容核验。证据为`validation/visual-audit-deployment.json`、`visual-audit-public.json`、`visual-audit-report-public.json`；完整问题/边界见[审计记录](VISUAL_AUDIT_2026-12-01.md)。任意门态兼容照明质感差异、真机验收及首次大文件下载成本保持明示。

仅main，release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07、feature仍2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4，公开元数据未变。后续证据提交不改变已验证应用、烘焙与报告画布。


## 2026-12-02 · 三维自动曝光与夜晚常亮公开验证

功能提交`4a089ef5f40e6228bfdb7e0655a3afbfbe799602`已部署main。三维/室内夜晚常亮、禁用关灯；白天手动灯态保留；三维按当前户型投影范围平滑测光，整栋/小区全景测光，二维固定曝光。三套公开HTML与本地Pages装配逐字节一致，见`validation/orbit-deployment.json`。公开Chrome桌面/390手机模拟的A/B/C六页启动、三维/室内互切、夜晚锁定、白天手动、测光/静态照明、全部纹理、屋顶/建筑快照/0写入/0外部请求通过，见`orbit-public.json`。

[实际三维前后比较](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/orbit-exposure.html)共24张WebGL画布/12对，公开四宽度1280/390/320/740各12组切换，26资源逐字节与hash一致，见`orbit-report-public.json`。原in-app标签页当前为65C原图3栋，已实际reload确认三维夜景开灯及室内常亮；没有强行改回历史B网址。原建筑/家具与全部离线烘焙不改，保存/账号同步继续暂停，模拟不称真机验收。

release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07，历史feature仍2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4，公开元数据一致。本次后续证据提交不改已验应用、报告或烘焙。


楼号修订公开验收：功能提交2078e71d5d9132ecd700141d3c2384d10767aa65已部署main。公开三应用入口与1514项runtime共115100838字节全部匹配；新编号资料库9资源（含3张原下载图和ZIP）逐字节匹配；当前图册83资源、21页/18图、417项目录/38来源、4宽/67PDF来源注释与原件页码入口通过；8组桌面/390手机真实WebGL位置、A/B/C、24层、夜晚常亮及0保存写入通过。正式release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。证据validation/building-numbering-{public,deployment,archive-public}.json及current-atlas-public.json。手机为浏览器模拟，后三栋仍是图面配准暂定，不因程序验证通过而升级为正式门牌核准。

公开验收：dfbf4f506046b9c9ef0a6a76270d6b02a9bc8d76已部署main。104资源逐项匹配，21页/18图、417资料/38来源、6CAD下载、四宽与来源入口通过；18图实际字体无互撞、无覆盖图像/墙门/楼栋、无越图框。13原JPEG字节不变。公开三应用入口按Pages隔离装配比对一致；release640878b保持。证据atlas-drafting-{public,deployment}.json及current-atlas-public.json。后续证据提交不改图册或应用。

公开验收：报告提交af2df5f合并远程图册更新后，以8e320d308c47ab999119396c143fcee2ca04a1a2部署main，[Actions 46890554098](https://github.com/aimspike/HangZhouPHMT/actions/runs/46890554098)成功。在线报告443个内容文件及manifest与本地逐项匹配；1440/390/320/740四视口各6组昼夜户型对比、六类筛选、翻页及图片通过，0页面错误/横向溢出。公开三应用入口按Pages装配与审计基线一致，release仍640878b。证据validation/effect-audit-20261202-{report-local,report-public,deployment}.json。后续此证据提交不改变应用或报告内容。

公开准备报告验收：d0d026aa50f33aa584a638441c3a7ca0dbd328af由Actions46910888948成功部署main，3个报告文件与本地hash一致，1440/390/320/740四宽无溢出，三项未解决事项/证据和看房链接正常。公开main metadata为d0d026a，正式release仍640878b。证据validation/release-preparation-20261202-{local,public,deployment,candidate}.json。此后验收记录提交不改候选应用或准备报告内容。


## 门、安装件与高质量光照（2026-12-03）

89B卧室门脱开及花洒装在玻璃上已修复：三类平开门各补三组双臂偏心铰链，原门洞、门体轨迹与贴墙开启保持；B/C花洒整套移西侧实墙，去除重复部件编号后缀后统一变换，B侧玻璃改东；C删玻璃后重建part范围。B/C阳台镜柜增加落地柜内背架，电视补柜面底座与立柱。建筑快照/门配置/原量化模型保持。76门实例1900态、208门对130000组合、76实墙射线112支撑连接通过；结构前后图26组，见quality-report/fixture-door-mounting/。

用户追加高质量光照已实施显式cycles-lightmap-v2：建筑/家具4096、AO1024、6次漫反射；OIDN RTLightmap独立chart，取消额外Gaussian；电脑1536/手机1024图集、512×256/256×128的16位反射（128 samples）。手机用HDR逐chart面积积分重填4px边界；按设备/纹理上限独立选择，家具LOD不跟随降级。原v1 baker保留，完整OIDN权重只在离线工具中经隔离Python float32管道使用。canonical采用external-png-v1，原PNG不变，JSON重复Base64去除，正常build核对作者/配方/formatter/输入hash。

六包累计记录7613.1进程秒，基准1701.9秒；两个GPU任务并行存在竞争，不是独占性能测试。建筑有效接收面像素2.19—2.56倍。PNG无损核对1931份，474625077→393939379字节；完整在线资源2063项426166916字节（基准1543项109477388），不是首开下载。元数据嵌入Base64原始输出668.50MB，引用式canonical41.69MB，原PNG仍独立保存。

真实本地gzip发送正文：手机三户型/两场景冷开5.09—6.73→5.52—7.15MB，+5.8%—9.8%；电脑6.74—8.62→10.13—13.53MB，+45.7%—61.8%。12组热开约46.8—54.0KB且runtime网络请求0；HTTP缓存关闭、独立SW开启，页头字节不计。建筑GPU纹理电脑8→18MiB/手机8MiB；解码缓存上限电脑160MiB、手机48MiB，不是全页显存。

效果对比30机位含固定基准曝光/实际AE，照明及反射稳定后采真实WebGL，源模型、相机、太阳与灯强度一致。89B同曝光纯墙ROI去二次趋势后的显示亮度残差标准差4.701→3.438/255，该局部指标含材质/编码，并非真值质量评分。画面及完整数据见quality-report/lighting-quality/、context/LIGHTING_QUALITY_20261203.md。

本地检查覆盖15个设备/纹理上限/WebKit/缺扩展profile、六包两档gutter/完整源hash、1931PNG像素、静态16位数据、家具显隐、夜晚/三维全天常亮、鼠标松手和移动、时段连续AE、慢网/503/缓存拒绝、已访问断网及无SW、B/C通行、手机横屏实际坐标与Pages11项。手机/WebKit/缺扩展均为模拟；任意改门/材质保持近似兼容间接基底，未全组合重烘焙。只推main，release640878b保持；公开部署结果另记。


## 本轮公开验收 · 门/安装件与光照v2

功能提交`55a01598d369964684b517bb01873a08b05fada8`已推main并由Actions47146243624部署成功。公开三个入口按Pages标题/只读设置命名空间转换逐字节核对，worker和inventory一致；2063个hash资源完整SHA256与体积全部匹配，共426166916解码后字节，实际响应编码正文404971615字节（这是全库验证，不是首开）。release远程及公开deployment仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。

公开Chrome桌面/手机模拟六页：两镜像、正午/夜间固定光照、两档纹理与16位反射、当前档位请求、家具显隐不重组、改门兼容往返、夜晚/三维常亮、屋顶及0设置写入/0站外依赖通过。用户实际B东/3-1803/清晨关灯室内URL两设备复核，主次卧3组铰链开/关/开保持连接。B桌面/手机独立资源缓存、热开runtime网络0、已访问断网重载及门态回退通过。

真正公开的夜间三维家装冷开正文（Resource Timing encodedBodySize，HTTP缓存/SW关闭，不含头）：A电脑13469689/手机7099167B；B电脑12789633/手机7114346B；C电脑11056178/手机6208601B。正文编码和每资源headers保存在quality-public-download-bytes.json，独立于报告本地gzip比较。全部原报告148文件及四宽交互核验通过；随后补入公开下载抽样表和public-downloads.json，当前报告及源数据更新另作证据提交，应用/图片/runtime字节保持。

证据：validation/quality-deployment-{shells,assets}.json、lighting-profile-public.json、quality-user-url-public.json、quality-public-download-bytes.json、quality-resource-public.json、lighting-mounting-reports-public.json。模拟不称真机微信通过；后续记录提交不改变已验应用和光照数据。
