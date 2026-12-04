# Codex 续接上下文

## 发布前独立审核与准备（2026-12-04，未正式发布）

已等待「效果提升 功能开发 问题修复」完成门/支撑与光照v2并公开验收；应用候选44158a6aebac872b1078add152219e889ff44753，干净main pull --ff-only后Git archive固定快照。本轮独立576请求组合、388稳定画布、84布局、6调试组、14缓存/故障、公开6页/12状态、scope和当前图册104资源/四宽复核通过。2063本地hash/版本契约及11项Pages装配通过；继承最终任务2063公开hash证明与当前inventory完全相同，没有重复下载426MB。门覆盖最终已补allStates及数量断言，76实例1900位置/208门对130000组合非空通过；等待期间发现风险不当成最终模型缺陷。

新增报告quality-report/release-review-20261204/、context/RELEASE_REVIEW_2026-12-04.md和版本说明草案；重新采集六宫格1800×2400与36秒720×1280/24fps无声草稿，真实WebGL无后期补光。旧promo保留历史不替换。未确认新增P0/P1，AUD-09/10/11/13已修，AUD-12柜前0.38m、真机/持续性能、地理配准和近似间接光边界保持。不改应用/烘焙、不推进release、不建tag。原始工具/快照在work/release-review-20261203，报告JSON保留误用电脑反射URL的首次超时及手机档重测通过说明。

报告提交b6284d5经Actions47247630357部署成功，438内容文件全hash、1440/390/320/740四宽全部筛选/翻页、海报和视频播放/每宽7点跳转公开通过，零页面错误。公开三套入口与冻结应用44158a6及worker/inventory一致，Git远程和正式站release仍640878b。证据validation/release-review-20261204-{public,deployment}.json；后续证据提交不改变已验应用/报告/媒体。本轮审核准备完成，正式发布未执行。

## 本轮公开验收 · 门/安装件与光照v2

功能提交`55a01598d369964684b517bb01873a08b05fada8`已推main并由Actions47146243624部署成功。公开三个入口按Pages标题/只读设置命名空间转换逐字节核对，worker和inventory一致；2063个hash资源完整SHA256与体积全部匹配，共426166916解码后字节，实际响应编码正文404971615字节（这是全库验证，不是首开）。release远程及公开deployment仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。

公开Chrome桌面/手机模拟六页：两镜像、正午/夜间固定光照、两档纹理与16位反射、当前档位请求、家具显隐不重组、改门兼容往返、夜晚/三维常亮、屋顶及0设置写入/0站外依赖通过。用户实际B东/3-1803/清晨关灯室内URL两设备复核，主次卧3组铰链开/关/开保持连接。B桌面/手机独立资源缓存、热开runtime网络0、已访问断网重载及门态回退通过。

真正公开的夜间三维家装冷开正文（Resource Timing encodedBodySize，HTTP缓存/SW关闭，不含头）：A电脑13469689/手机7099167B；B电脑12789633/手机7114346B；C电脑11056178/手机6208601B。正文编码和每资源headers保存在quality-public-download-bytes.json，独立于报告本地gzip比较。全部原报告148文件及四宽交互核验通过；随后补入公开下载抽样表和public-downloads.json，当前报告及源数据更新另作证据提交，应用/图片/runtime字节保持。

证据：validation/quality-deployment-{shells,assets}.json、lighting-profile-public.json、quality-user-url-public.json、quality-public-download-bytes.json、quality-resource-public.json、lighting-mounting-reports-public.json。模拟不称真机微信通过；后续记录提交不改变已验应用和光照数据。

## 门、安装件与高质量光照（2026-12-03）

89B卧室门脱开及花洒装在玻璃上已修复：三类平开门各补三组双臂偏心铰链，原门洞、门体轨迹与贴墙开启保持；B/C花洒整套移西侧实墙，去除重复部件编号后缀后统一变换，B侧玻璃改东；C删玻璃后重建part范围。B/C阳台镜柜增加落地柜内背架，电视补柜面底座与立柱。建筑快照/门配置/原量化模型保持。76门实例1900态、208门对130000组合、76实墙射线112支撑连接通过；结构前后图26组，见quality-report/fixture-door-mounting/。

用户追加高质量光照已实施显式cycles-lightmap-v2：建筑/家具4096、AO1024、6次漫反射；OIDN RTLightmap独立chart，取消额外Gaussian；电脑1536/手机1024图集、512×256/256×128的16位反射（128 samples）。手机用HDR逐chart面积积分重填4px边界；按设备/纹理上限独立选择，家具LOD不跟随降级。原v1 baker保留，完整OIDN权重只在离线工具中经隔离Python float32管道使用。canonical采用external-png-v1，原PNG不变，JSON重复Base64去除，正常build核对作者/配方/formatter/输入hash。

六包累计记录7613.1进程秒，基准1701.9秒；两个GPU任务并行存在竞争，不是独占性能测试。建筑有效接收面像素2.19—2.56倍。PNG无损核对1931份，474625077→393939379字节；完整在线资源2063项426166916字节（基准1543项109477388），不是首开下载。元数据嵌入Base64原始输出668.50MB，引用式canonical41.69MB，原PNG仍独立保存。

真实本地gzip发送正文：手机三户型/两场景冷开5.09—6.73→5.52—7.15MB，+5.8%—9.8%；电脑6.74—8.62→10.13—13.53MB，+45.7%—61.8%。12组热开约46.8—54.0KB且runtime网络请求0；HTTP缓存关闭、独立SW开启，页头字节不计。建筑GPU纹理电脑8→18MiB/手机8MiB；解码缓存上限电脑160MiB、手机48MiB，不是全页显存。

效果对比30机位含固定基准曝光/实际AE，照明及反射稳定后采真实WebGL，源模型、相机、太阳与灯强度一致。89B同曝光纯墙ROI去二次趋势后的显示亮度残差标准差4.701→3.438/255，该局部指标含材质/编码，并非真值质量评分。画面及完整数据见quality-report/lighting-quality/、context/LIGHTING_QUALITY_20261203.md。

本地检查覆盖15个设备/纹理上限/WebKit/缺扩展profile、六包两档gutter/完整源hash、1931PNG像素、静态16位数据、家具显隐、夜晚/三维全天常亮、鼠标松手和移动、时段连续AE、慢网/503/缓存拒绝、已访问断网及无SW、B/C通行、手机横屏实际坐标与Pages11项。手机/WebKit/缺扩展均为模拟；任意改门/材质保持近似兼容间接基底，未全组合重烘焙。只推main，release640878b保持；公开部署结果另记。

功能8137572b95f34d8dfc5271cbf28d960997a497e2已部署main并公开验收。三套入口、worker/inventory按Pages隔离转换匹配；唯一变更common全SHA256核对，实际gzip 97,501字节，1542未变资源继承25605ec公开基线。B桌面/手机16个时段状态逐帧、三户型旧记录/URL24组合及跨户型手动灯态、手机冷/热/已访问离线通过。报告6文件/四宽64选择、2条实际曝光曲线和全部画面解码通过。0页面错误/站外依赖/设置写入；release Git与公开元数据仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。后续验收记录提交不改已验网页/图片/runtime字节。

## 三维白天常亮与时段过渡（2026-12-03）

2026-12-03按用户新要求：普通三维/整栋/小区总览的室内灯全天强制常亮，覆盖旧白天默认关灯规则；室内漫游白天仍默认关、允许手动，夜晚常亮。daytimeLights单独保存本次手动选择，三维强制值不覆盖它；模式往返、旧设置只读和URL/cross-family灯态按此分离，账号设置写入继续暂停。

切时段调用autoExposure.beginTimeTransition，当前漫反射烘焙就绪即可参与测光，不等待反射完成；反射继续按原规则加载。短期稳定等待60ms/采样100ms、提亮1.15EV/s/压暗1.35EV/s、时间常数0.35s，最长4秒后回普通速度。整个过程不跳设曝光，不更改曝光范围；普通相机运动仍原250ms/450ms/0.42及0.65EV/s策略。几何、UV、照明/AO/反射资产和所有原烘焙input hash保持，无需重烘焙。

本地三户型×PC/手机/WebKit/缺扩展12组合共96时段状态，逐帧最大曝光步0.0675EV（50ms上限），B20实际鼠标/松手/平移仍通过；旧设置/URL24组合及跨户型灯态通过。相同灯控规则下单独对比旧/新曝光：B桌面夜→正午进入稳定值±0.12EV的时间，三维3.90→1.63s，室内5.47→1.87s；手机三维3.84→1.51s，室内5.28→1.85s。每次计时含当次加载/解码，不代表固定网络或真机性能。详见quality-report/orbit-daylight/及validation/orbit-lights-transition.json/gzip；报告图区分真实旧网页关灯vs新常亮画面、以及相同常亮规则下仅换AE实现的曲线。main开发，不发布release。


## 2026-12-03 接缝闪烁、调试与65C

功能41ecdc2d7d0f0a1cbcc2736cc1ccf8f718c85387已部署main并公开验证：三套入口按Pages隔离转换、worker/inventory逐字节一致；171变更资源全hash匹配，1372未变资源继承已验基线且inventory逐项保持。报告280文件/四宽104选择、图册104文件/四宽/21页打印与来源检查通过。89B桌面/手机两方向三维/室内8移动组合与四调试模式/几何材质恢复、触屏轻点查面通过；C四组布局/方向、夜锁、门扫掠/关闭、实黑标记、PC/手机冷/热/已访问离线缓存通过，零页面错误、站外运行依赖或设置写入。release Git与公开元数据仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。后续验收记录提交不改变已验网页、模型、照明、报告或图册字节。

建筑同向共面差集仅在render期间使用，保留uv2/houseStaticUV并finally恢复源几何；全高A/B/C有效重复对690/665/494→0，Float32微米边缘残差单列。设置→模型调试有归属/线框/法线/深度、透明面和原始面对照，点击查面；诊断不参与测光/反射。厨房吊轨顶盖避侧板/端盖，C对应完整重烘焙。A/B实导场景完全保持，只刷新共用依赖hash。

65C床宽1.20m、沙发朝北电视、西侧小餐吧、厨房双片吊轨南侧收叠；卫浴马桶朝东，花洒靠西实墙避北窗。次卧南0.55m/床尾0.79m，柜前0.38m仍受限。B/C实黑结构待核标记修复、REV05图册21页逐页目视；不得认定承重。详情见C_REDESIGN_DEBUG_20261203.md及quality-report/c-redesign-debug/。仅main，release不动。


2026-12-03 AUD-11夜间小区：从干净main0262bb3成功pull --ff-only后实施。site-context仅室外MeshStandard加冷色法线相关散射，地面原单贴图扩暖光池并配示意街灯，无逐灯实时阴影；cap clone保留编译钩子。主模板测光signature含buildingWide/communityWide，视域变化重置测光历史但不跳设曝光。曝光上下限、室内照明/模型/烘焙保持。本地12环境×户型、36稳定画布/60切换，最大0.0325EV；12室内固定曝光隔离像素11组完全同，B桌面正午4通道差1/255。详情见COMMUNITY_NIGHT_20261203.md及quality-report/community-night/。用户随后追加65C床加宽、卫生间/马桶、玄关旁厨房门过长、客厅/沙发重设计及平面结构标记，须在AUD-11优先收尾后继续处理；未取消这些追加要求。

2026-12-03最新修复：默认家装A、65C玄关通路与89B主卧平台边界；本轮从干净main同步至d600547后实施。详见[修复与验证](SOFA_WALL_DEFAULT_20261203.md)。此修复覆盖下方旧65C东墙沙发与89B b-wall-09低栏杆描述；图册REV04按当前实墙更新，不覆盖此前总平/图签/门窗索引改进。原件、A室内模型/烘焙、C毛坯保持；main开发，release不推进。

功能990d903已部署main并完成公开验收：3 shell/worker/inventory与本地一致，1543资源108,661,895字节全hash通过；14启动场景、4组PC/手机两镜像实际画面/墙射线、6组冷/热/已访问离线通过。报告16文件与图册104文件、四宽与18图实际字体检查通过，0错误/站外依赖/设置写入。记录见sofa-wall-*.json；release640878b保持。后续验收记录不改变已验应用/资源/图册/报告。

2026-12-03图册第三次复核：S01—S03按G01逐项转绘主楼、低层配套、楼外梯、道路边线、停车及坡道，纠正南侧100㎡活动名称、补东南300㎡活动区，楼号待核边界保持。平面墙体采用原转角补片与正交闭合轮廓，SVG/DXF共用；红斜线明确为原图实黑、非已确认承重。四向图增加23开口的平面索引、编号及宽度约值，普通窗竖向待核。详见[本轮制图复核](ATLAS_REVISION_20261203.md)。原件、三维和烘焙不变。

## 手机横屏AUD-10（2026-12-03）

本轮在C:/PHMT干净main ce93a05成功pull --ff-only后开发。A/B/C在568×320与740×360实际点击zoomIn中心均复现命中communityOverview。主模板增加统一横屏布局：building-action横排固定在底部工具栏上方8px，toolbar高度按44px按钮+10px边框内边距=54px计算；顶栏/时段/快捷/面板/工具栏加入左右safe-area，保留底部safe-area。横屏time/decor/light与缩放点击高44px；walk装修快捷移至右侧，解决667×280短可视高度下与前进键交叠。纯CSS，运行时/模型/烘焙/inventory不改。

`validation/verify-mobile-landscape.cjs`使用真实触屏坐标点击、每控件5点命中、矩形交叠、缩放/场景动作独立、夜晚锁灯/白天灯控、三模式、旋转/刘海safe模拟和设置关闭/选房检查；手机/WebKit均为模拟。中间截图和旧版6组复现于work/mobile-landscape-20261203/，本地及公开结果另存mobile-landscape{,-public}.json。完成后关闭TODO的AUD-10，AUD-11/12保留，release不推进。

本地Chrome三户型各10视口连续旋屏30组、WebKit三户型重点10组、桌面真实鼠标6组、窄横屏/短高/刘海夜晚补验9组均通过。WebKit同一进程连续多次resize有停滞，改独立浏览器从390×844单次旋转后核控件；未将其连续resize压力计为通过。分别记录mobile-landscape{,-webkit,-desktop,-night}.json，单控件5点命中、零矩形交叠/越界/横溢出，真实＋/－不改overview，场景/恢复各自生效。1543原runtime、worker/inventory、模型和烘焙均未改；资源完整性/40模型往返及Pages11项通过。仅CSS和3页shell重构，无需重烘焙，公开验收待push后继续。

功能f4acfbbc3bcfa05e969c86aa321ac2ac843c2217已部署main，公开3 shell按Pages隔离装配一致，1543资源inventory/worker与ce93a05完全相同，未重复下载原资产。公开Chrome三户型各portrait390/568×320/740×360/568带44px左右21px底safe模拟共12组、WebKitA两横屏2组，共70布局状态通过，0页面错误/站外请求。实际坐标＋/－不误切场景，场景与恢复独立，夜晚常亮/白天切灯、模式/选房/面板正常。证据mobile-landscape-{deployment,public,webkit-public}.json；TODO AUD-10关闭，AUD-11/12保持。release仍640878b，后续记录提交不改已验CSS/网页/资源。

## 发布前准备（2026-12-02，未正式发布）

已按用户要求等待「效果提升 功能开发 问题修复」及「资料收集整理」完成。固定候选main cab49c00a8fbfe76950ad182edea87061a4e0f40；AUD-09已公开验收关闭，其他AUD-10/11/12仍P2。候选工作区干净并pull --ff-only；公开三HTML/worker/inventory与候选一致，全1543本地hash通过，release640878b保持且是候选祖先。公开应用9b109b0与候选仅证据/文档差异，不重新标全公开资产已下载。准备文档见[RELEASE_PREPARATION_2026-12-02.md](RELEASE_PREPARATION_2026-12-02.md)，在线入口quality-report/release-preparation-20261202/。本轮仅准备，不推进release、不建tag；旧视频/六宫格来自11-26，不作新候选素材。剩余问题及此前有问题先不发布约束保持。

## AUD-09修复与移动镜头专项（2026-12-02）

用户追加要求修复P0—P1和实际移动镜头查闪烁；当前无P0，P1只有AUD-09。本轮在C:/PHMT干净main 141c9eb成功pull --ff-only后连续开发，旧worktree无需切回。兼容贴图原来仅绑定源material，分房间clone仍读fallbackBlack；仅修绑定仍存在旧兼容能量与Cycles差异。现失配态保留当前装修的Cycles天空/灯光间接基底，日光用原兼容太阳/反弹及实时门段，反射捕捉当前场景，stats.compatible=true、enabled=false与原失配reason保持，不冒充固定匹配。下载ensure与当前apply分离，整组资源就绪后提交并用request token取消过时提交；无全局曝光/灯倍率变化、不改几何或烘焙。

验证脚本为validation/verify-compatible-lighting.cjs、verify-compatible-transitions.cjs、verify-camera-motion.cjs。移动脚本MOTION_ROOMS=1检查实际29房间；普通模式检查室内/三维/整栋/小区和改门兼容态。图册生成scripts/build_compatible_report.py依赖work/p1-lighting-20261202原始截图及最终validation结果，入口quality-report/p1-lighting-motion/。默认三户型在同机位/.85曝光/固定天空时间与141c9eb逐像素完全一致。旧审计388图与4项问题为原版本记录，当前修复状态以TODO最新项和本轮报告为准；AUD-10—12仍P2，真实手机/微信与任意材料多次反弹仍有边界。

本地12环境/户型组合共504回退状态通过；实际拖动/松手/平移120总览与兼容场景7241帧，逐29房间PC/手机×昼夜镜像116组8117帧，合计236组15358帧，室内松手均亮变化最大0.00996/255。110组房间确有平移，6组因墙/家具碰撞保留旋转与松手检查；未把受阻位置强行穿墙。地面四环境144深度视角0穿出/重复覆盖；慢包与交错请求594帧，最大曝光步0.000906EV。家具显隐64组、缓存/已访问离线、三套standalone、1543资源/原40模型往返和Pages11项通过；报告1280/390/320/740四宽、3对比和8选帧控件通过。移动原始采样gzip无损存validation/camera-{motion,room-motion}-samples.json.gz，主JSON为摘要。WebKit颜色输入需按type属性发input（平台可能呈现text），早期测试超时为事件类型错误，修正后504组完整通过。公开验收待本轮push后继续。

公开验收完成：功能48cb2b3，报告换行hash修正9b109b0504f3c50522fb23b7d4806a339b5856f0已部署main。3应用入口/共用common/worker/inventory及80报告文件匹配；1542未改资源inventory沿用141c9eb已验基线，未重复全量下载。公开PC/手机三户型108回退状态、B20移动场景1133帧、报告四宽全部通过，0页面错误/站外请求。网络量测分开记录：SW禁用/HTTP缓存禁用的B夜晚室内冷开8402544编码字节、首次改门1269788字节；另起SW上下文54个runtime请求均命中独立缓存，Page CDP看不到worker网络优先HTML传输，因此不报告热导航总字节为0。证据compatible-{deployment,lighting-public,network-public,report-public}.json与camera-motion-public{,-samples.json.gz}。TODO中AUD-09已关闭；AUD-10—12仍P2，T01整体和真机验收继续。release仍640878b。后续记录提交不改变应用或报告字节。

## 当前版本效果审计（2026-12-02，只记录问题）

main `05ab15e`不可变快照及对应公开三入口审计确认4项未解决：AUD-09/旧VIS-04改门回退后持续大面积发黑（P1），AUD-10横屏小区按钮遮住＋且误操作（P2），AUD-11小区稳定夜景过暗（P2），AUD-12已知65C次卧南侧0.485m紧凑通道转独立布局待办（P2）。均已加入[TODO](TODO.md)，复现/验收/边界见[本轮记录](VISUAL_AUDIT_2026-12-02.md)及[在线报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/audit-20261202/)。

完成桌面/手机504基础全组合＋WebKit/缺扩展72重点状态，388张稳定画布；112家具显隐状态/1344帧、84布局、14资源/故障、32住宅地址、24外壳组合及1543当前runtime文件hash。状态断言通过不代表视觉零问题；公开稳定复拍确认门回退与夜景，原始JSON含本地服务中断排除和独立重测说明。真机微信、持续性能及未核门牌边界保持。只更新main审计报告与待办，不修应用、不烘焙、不发布release；release保持`640878b`。T07优先和T04/T05后续顺序保持。

2026-12-02制图修订：当前图册18图按[制图与原图复核规范](DRAWING_STANDARD.md)重制；四栋外观/入口、改窗后立面和材料细部使用W01可见提升图像，原JPEG字节登记来源；平面采用分层SVG线稿，新增6份毫米DXF。注释置图外并检查文字与图片/墙/门/楼栋碰撞。原始整页仍只通过短来源链接进入，四向施工立面缺件，未造窗格。三维和烘焙不变。

## 第二轮资源传输优化与长期标准（2026-12-02）

已部署main 7afd0f6，完整公开资源核验1543文件109229071字节通过，CI成功。最终基线e06e5ac（同步楼号/图册修订），手机首开A6.669/B6.630/C5.828MB、相较首轮再降约21%；回退218/209/158请求变9/9/7。24画布中B桌面正午5个通道相差1/255，其余23组完全一致，原模型/索引/PNG字节往返均一致，报告如实写最低位边界。线上三个入口/worker/inventory全量匹配，实际索引194KB/沙发模型221KB，scope隔离与报告四宽度通过；部署细节与公开加载证据见DEPLOYMENT最新节及resource-opt-public-*.json。原release保持，不自动发布。

用户要求实施资源分类报告建议并作为后续制作标准。先获用户授权保留历史merge本地床头验证与远程main，解决DEPLOYMENT文档冲突。`split_resources.py`保留原烘焙/模型输入，家具索引delta-int32、量化模型PHMTZP1内置zlib、PNG逐图选择更小像素无损版本、兼容回退按基础/侧太阳/反弹256KiB左右分包；loader在纹理创建前还原原PNG URL，UV/纹理参数不变。引擎/common/metadata并取、模型/索引并取；common统一暂停设置导出文件名以复用URL。首次HTML直接交worker缓存，去重复下载；资源缓存180MiB/2048条、批次近似LRU/核心代码优先。pako2.1.0随同站common提供，不依赖CDN/DecompressionStream/服务器bin gzip，许可保留。

40模型LOD原量化字节、6份家具光照索引往返一致；1411个原PNG像素字节一致，传输选择合计省约5.04MB全状态数据。原几何/门/家具/烘焙未改，无需重烘焙。`RESOURCE_STANDARD.md`约束后续制作，AGENTS/README/RESOURCE_LOADING链接，Pages CI增加资源格式/引用/数组往返/公共代码复用检查。验证与实际字节见`resource-optimization.json`，同机位/曝光/天空时间24画布对比，最严格结果逐项保留；模拟不称真机。报告`quality-report/resource-optimization/`。仅main，公开部署完成后补证据，release保持。
2026-12-02楼号纠正：当前采用北排西2东1、南排西3东4；1号楼东北靠诚业南路由用户确认，2/3/4按销售鸟瞰相邻关系暂定配准，未获正式门牌对照。G01/P03只提供工程号，不直接作为最终楼号；原图保留，旧复核结论撤销最终门牌用途。见[编号核对与原图问题](../references/phmt/building-number-20261202/README.md)。三维环境同步位置，室内/烘焙保持。

当前补充（2026-12-02）：房屋选择区已收紧为楼号/楼层/户号三列，桌面36px、触屏40px点击高度，房间仍置顶。“显示家具”原来错误选择bare光照，与家装A墙面材质不匹配后退出固定烘焙；现改为按decorPreset选照明，显隐不重组atlas或固定反射，动态回退反射仍更新。墙线/家具/原照明资产不改、不重烘焙。本地及公开验收结果见本轮visibility/compact记录，当前任务在work/residence-selector连续编辑，勿改原main分叉。

本地三户型×PC/390手机/WebKit/缺扩展12组，共112显隐状态/1344帧、隐藏时84灯态、真实毛坯/家装切换及自定义材质回退通过。固定曝光的天花均亮变化最大1.20%（家具/实时阴影像素允许改变），atlas/反射revision/光功率/材质/请求数保持；真实自适应曝光另验13帧/组，最大单帧0.00155EV。房屋三列13视口/户型检查通过，桌面高度208→91px、手机220→95px。B桌面/手机按需/热缓存/已访问离线、1514资源完整性、原模型烘焙未改、Pages11项通过。证据`furniture-visibility-lighting.json`、`furniture-visibility-resource-{loading,packages}.json`、`residence-compact-local.json`。手机/WebKit/缺扩展均为模拟。

功能561e1ed已部署并公开复验：3个应用入口、worker/inventory和3个新bundle一致，1511未改资源沿用先前完整验收的hash。公开PC/390手机A/B/C共64显隐状态768帧、42灯态、材质回退/预设切换/曝光、用户3-402原URL36帧通过；房屋选择13组通过，证据`furniture-visibility-{deployment,lighting-public,user-url}.json`和`residence-compact-public.json`。release640878b保持，后续记录提交不改应用。

功能726fba7b276eb336b320c4bc05664170946955f0已部署main（Actions46860776880）；公开三个应用入口按Pages隔离装配比对一致，1514个runtime资源115096770字节全量hash匹配，worker/inventory一致。公开PC/390手机共32组楼栋×户号切换通过，真实户号与模型/镜像/环境高度联动、跨页装修/时段/白天灯态/视图保留、夜晚常亮与无写入通过。报告43文件（42图）逐字节匹配，1280/390/320/740四宽各16组对比切换和8光照图通过。证据residence-{deployment,selector-public,report-public}.json。release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。户号地理朝向仍暂定，面积精确记录限18层16样本，其他层为明确标注的同列参考。


当前补充（2026-12-02）：真实户号入口与89B餐区修复见[RESIDENCE_CATALOGUE.md](RESIDENCE_CATALOGUE.md)。默认1-1801，四栋住宅2—24层01—04；1/4中间匹配C、2/3匹配B，户号地理东西配准仍暂定。B餐区改厨房南墙双人卡座，连续通路最窄0.930m；A/C照明和B毛坯保持。源码与报告验证后只推main，不推release。原C:/PHMT/main上一轮记录分叉保留，本轮在work/residence-selector基于已同步origin/main开发。


## 当前图册与全部资料目录（2026-12-02）

用户要求所有户型、小区平面、各楼外立面并注明原始出处；后续要求报告只保留最终数据，原始数据以短链接出现。本次21页PDF、18张SVG/PNG、408项公开资料目录、34短来源入口已入库`references/phmt/current-atlas-20261202/`及相同docs/library副本。正文无原图/原件附录，PDF60来源注释可点击；A/B/C当前墙线独立、全套镜像、平台不封窗。G01总平及四栋轮廓正交概化；四栋24层。共用材料做法合并；四栋北立面缺正式图，只标已知体量，南/侧立面为公示效果归整，非施工窗数或尺寸。暗红实黑承重待核。详见`CURRENT_ATLAS.md`。五个旧资料库入口/ZIP/hash与builder/template已联通。报告不改三维/建筑/烘焙/赞赏码。

开始main d56452a有其他会话家具修改，保留现场，独立work/current-drawing-atlas从origin/main干净pull --ff-only。图册提交7f9f603，合入同时完成的main床头调整7a67ec6后，以7ca8ecb推送main；两者引用墙线与references不冲突，原资料来源链接固定到编制提交。21页最终目视、77资源hash/78ZIP成员、三类六图/18SVG、34来源/408目录、4宽/21打印页无溢出、搜索筛选、0页面错误/站外请求，Pages11项通过。公开7ca8ecb已验证：79资源与本地逐项匹配，4视口/21打印页/18SVG、34来源页及页码链接、408项目录搜索筛选、60相对目标通过；5个旧库更新后的目录与ZIP均匹配。证据`validation/current-atlas-public.json`、`validation/current-atlas-deployment.json`。正式release未发布；后续文档证据提交不改变图册资源。


## 床头与开门分侧修正（2026-12-02）

用户要求床头贴实墙且不与开门停靠墙同侧。已按原图方向将89B主卧由西移东、次卧由东移西，65C次卧由东移西，床头柜随床移动；65C主卧西墙及89A主西/次东原本符合，保留。镜像整体翻转，不改墙线、门洞或门配置。apartment-decor.js在合并前从upholstered headboard真实顶点保留headboard边界/方向；验证墙段实心无开口、背面间隙约0.18mm且不是door opening/parkingWall。B/C桌面/手机/WebKit/缺扩展×两朝向16组、160灯态、门25步/成对625态、闭合及5cm网格全屋连通通过；A高/手机真实合并后软包顶点两镜像4组接触/门侧分离通过。

只变B两床两柜和C一床一柜，其余家具包围边保持。导实际bare/a/a-mobile，建筑snapshot、非装修对象和bare场景逐字段一致；四包APARTMENT_DECOR_ONLY重烘焙家装高/手机照明AO反射并保留原bare lighting，verify-headboard-sources.py对d56452a验证。A源码/模型/静态照明完全不变，建筑回退图不变。旧middle-decor-source-equality保留历史记录，当前任务证据headboard-source-equality.json/headboard-moved-items.json/headboard-a.json及更新middle-decor.json。

本机PrimaryRuntime在烘焙过程中由v26-1130更换为v26-1201-1055，旧进程中断；从已完成包续算并恢复中断中间包的bare数据后完整重算受影响包，最终四包authoring/input hash和独立bare payload精确检查通过。新版路径通过Get-AppxPackage取得，临时ps1/log/旧HTML均在work/headboard-20261202；Blender临时项目不提交。报告已刷新28当前画布＋3张上一轮直接对比＋2原图，共36个img引用、33个文件；三张床新增headboardRecords同相机/曝光。功能7a67ec6cfcb6a989afbe5b10a26cdf81cc2db352已部署main。公开A/B/C入口与Pages装配逐字节一致，1513个runtime资产115774333字节全量匹配；worker/inventory一致。公开B/C×PC/390手机×两镜像8组床头实墙/软包背面接触/门洞墙与停靠墙分离、门全扫掠/关闭无缝/全房间连续通行、112灯态、夜晚常亮/三维与室内曝光、原建筑快照和0写入/0站外依赖通过。A原床头高/手机两镜像4组也通过。报告四宽36图引用/33文件字节一致，含三张床与上一轮直接比较。证据headboard-{deployment,deployment-assets,public,a-public,report-public}.json。A线上instrument路由初次continue覆盖common补丁，改fallback后完整通过；直接公开无注入启动/静态照明也核对ready无error。release640878b与feature2bbbfe1保持；后续记录提交不改已验应用和图。

## 中间套家装A与门靠墙（2026-12-02）

2026-12-02中间套家装A重新布置：89B西墙卡座餐区、冰箱移餐区东北、书桌贴东墙、卧室床柜重排；65C北侧卡座小餐区、东墙双人沙发与南端靠墙边几、次卧0.90m单人床及0.50m深柜、卫浴柜北收。原墙线/门洞/900mm内衬与平台不封窗保持。B/C房间门90°贴侧墙、厨房180°沿墙，入户门外开180°避厨房扫掠；外部公共走廊/邻户门缺标准层节点，实施需复核。每门25步实际定向碰撞、各门对625态、关闭射线、家具/墙和5cm网格连通验证；B餐区东1.352m/客厅1.118m、C桌沙发1.168m，C次卧南0.485m局部受限明确报告。高/手机、毛坯/A及镜像四包Cycles照明AO反射重算，建筑快照和回退图不变。A可选门参数不适用，实际bare/a/a-mobile导出逐字段与原scene完全一致，仅刷新共用源码校验hash，A照明payload保持。新资源继续按需和hash缓存。报告quality-report/middle-decor/；正式release不推进。

本地16组几何/朝向环境、160灯态、A桌面/手机80次房间选择、B/C缓存及所有纹理、四包13320项编码gutter、850份原资产拓扑和Pages11项通过。原门碰撞诊断AABB包含转动空三角，现按定向投影检测；几何实证见validation/middle-decor.json，源不变证据middle-decor-source-equality.json。所有手机/微信UA/WebKit为模拟。功能0859d2ef39e37c520f631b019b5bdb8ad3661d55已部署main。公开A/B/C三HTML与Pages装配逐字节一致，1513个runtime资产115682179字节全量匹配（所有状态总量，不是首开下载）；worker/inventory一致。公开PC/390手机B/C八组朝向几何、112灯态、门全扫掠/闭合、全房间通行、夜晚常亮与三维/室内曝光、建筑快照/屋顶及0写入/0站外依赖通过。报告四宽1280/390/320/740、30图（含两张来源页）与30文件字节匹配。证据validation/middle-decor{,-public,-deployment,-deployment-assets,-report-public}.json。release640878b、feature2bbbfe1实际部署保持。后续记录提交不改应用与资源。

## 拆分资源与按需缓存（2026-12-02）

用户明确要求拆分资源＋按当前需要下载＋独立缓存，覆盖旧单HTML规则。开始main干净并成功pull --ff-only。`split_resources.py`在原构建校验后将内嵌数据转为内容hash独立文件，`docs/runtime/`共享引擎/common、40个原模型LOD、去重原PNG和各户型metadata；PNG逐字节/模型量化数据不改。A/B/C shell约174/137/135KB，资源完整索引`docs/resource-inventory.json`。`--standalone`只额外输出work/resource-build便于比对，站点不发布大单文件。

`resource-loader.js`同站4并发JSON/代码队列，先注册scope内worker后加载小metadata/engine/common；当前家装A才加载当前设备LOD模型和对应家具索引（B不含未用sideboard/pendant，C另不含study-desk），毛坯不取模型。动态切家装捕获UI事件，完成后才建家具，异常保留毛坯和可重试入口。初始缓存A装修只读识别guest/account，settings-storage仍enabled:false。PBR仍按material使用时TextureLoader取图，初始毛坯跳过暂存默认木材贴图；图、模型、家具索引未动原源。

`static-lighting.js`按非零天空/太阳/灯权重取PNG，夜间不取日光，关灯不取灯基底；反射进室内按当前房间单独取。固定默认态不用219/216/159兼容图；改门/材质/隐藏顶后`houseFallbackLighting`延迟取当前侧/昼夜所需兼容图，旧固定光照等待新图完成再切回退，曝光等待loading状态。uv2映射保留。所有canonical烘焙、室内几何/门/家具/太阳不改。

`resource-sw.js`按部署路径隔离CacheStorage：只缓存实际请求的hash资源（180MiB/420条近似FIFO，12个新请求后维护），不预缓存全站；命中cache-first，不受HTML更新影响。页面network-first带8秒限时、失败回退已访问页缓存；首次控制后单独记住小HTML，离线不检查worker更新。缓存quota/拒绝回退network，失败响应不缓存；gzip响应重新封装时移除encoding/length防重复解压。main worker scope不碰release/feature。未访问状态离线无保证，Windows WebKit offline transport有internal error，测试只认其在线缓存和渲染。

本地验证资源包1513文件/约115.4MB（全站所有状态总量，不是首开量）、40个模型LOD原字节及所有烘焙输入保持。PC/390、740缺ANGLE-HDR-depth、WebKit、禁用Service Worker的A/B/C均检查当前包、LOD、两镜像/昼夜、房间反射、兼容图延迟、缓存及屋顶/快照/0写入/0站外依赖；WebKit不断言Playwright的fromServiceWorker标记，仅核CacheStorage内容，离线导航internal error如实列未验。缓存拒绝/503/16秒延迟/家具重试、guest/account保存只读、房间导航PC/手机6页232次点击和Pages11项通过。三套当前构建嵌入版vs分包同机位/曝光画布像素差0。光照换状态保留上个已完成atlas，数据到齐才切换，测光期间等待，不显示空兼容黑图。

实测基线e90273c，gzip本地HTTP服务器发送字节（普通HTTP cache禁用、worker保留）：A旧36.89MB→家装9.05MB/毛坯4.19MB，B38.33→8.79/4.67，C32.50→7.63/3.74；家装降75.5/77.1/76.5%。二次访问约51.3/44.1/43.8KB，runtime网络请求0。用于量测的8888审计server/日志在work；不把字节等同固定秒数或真机性能。报告`quality-report/resource-loading/`四视口及5资源匹配。

功能88f57a0已部署main，三HTML与Pages装配逐字节一致，1513个hash资源共115397836字节、worker与inventory公开全量匹配；报告四宽/5资源匹配。`resource-scope-public.json`确认scope仅preview/main，release页面无controller，跨户型共享engine命中worker，deployment元数据不进缓存。公开A/B/C×PC/390手机六页冷/热/状态/两镜像/房间反射/兼容图/已访问断网、屋顶0缺口/快照一致/全部当前纹理、夜晚常亮/自动曝光/0设置写入/0站外依赖全部通过，证据`resource-loading-public.json`；release640878b及feature2bbbfe1保持。后续记录提交不改变应用或资源。

## 房间选择置顶、移除楼层与透明楼栋（2026-12-02）

用户要求房间选择放最顶、按实际房间选择，去掉“楼层与透明楼栋”。开始main干净，按git-sync-before-feature成功pull --ff-only。设置标题后首区为房间选择，直接用各户型rooms除equipment生成：A10/B11/C8，补回A过道、B/C玄关和B过道；设备平台不作为房间入口。按钮增加aria-pressed，选房间同步材质编辑房间和选中状态。户型/朝向独立保留在下一节。

删除楼栋选择、楼层滑块、透明结构开关及高度说明/重复小区按钮；旧缓存floorLevel/showBuilding不恢复，缓存数据仍只读保持。实际视景维持默认18层，building链接保留定位兼容；无透明楼栋scene节点，`createHouseBuildingBounds`只提供整栋取景范围，保留实心环境外壳、整栋/小区主界面按钮和既有B/C配准。旧interior.js/apartment-decor.js中的历史ghost函数不调用，不改静态烘焙输入hash。

逐房间实际点击发现A餐厅机位在客厅区域；`placeInSelectedRoom`仅约束房间导航，按实际房间矩形和clearAt寻找最近可通行位置，保持看向房间内容。原captureView机位不改，不改几何/家具/墙/门及全部烘焙快照；夜晚常亮和三维/室内曝光继续。

本地`verify-room-navigation.cjs`桌面三页＋390/320/740缺ANGLE-HDR-depth/Windows WebKit共15组、406次实际房间按钮点击通过；桌面三模式×两镜像、移动室内×两镜像，逐个检查名称/选中aria/材质房间、相机在房间内且clearAt可通行。入口顺序、真实房间列表、移除DOM/透明scene节点、历史24层/透明on忽略且原记录不写、跨户型导航、实心整栋/小区、夜晚强制on和昼间手动/模式保持、曝光稳定、屋顶0缺口/全部纹理/快照一致通过。三户型桌面/手机6页file离线与Pages10项通过；来源配准/全部室内烘焙输入不变。记录`room-navigation{,-mobile,-offline}.json`；初次测试要求13纹理与构造A空材质缓存不符、以及未关闭移动遮罩就点后面控件的测试动作均已修正后完整通过；没有修改产品缓存恢复。手机/微信UA/WebKit为模拟。公开验收待部署后补记。

功能869ccff已部署main，三HTML与Pages装配逐字节一致，见`room-navigation-deployment.json`。公开A/B/C×PC/390手机6页共232次实际按钮点击、两镜像/桌面三模式、相机位置/通行、材料同步、顶部顺序、旧控件/透明scene为0、旧缓存忽略且原记录保留、跨户型导航、实际环境/整栋取景、夜晚常亮和三维/室内自动曝光、屋顶0缺口/烘焙快照、0写入/0外部依赖全部通过，见`room-navigation-public.json`。release640878b、feature2bbbfe1部署保持；后续验收记录提交不改已验页面。

## B/C 中间套与整栋外表面配准（2026-12-02）

用户反馈两种中间套与整栋布局不符。本轮开始main干净并按git-sync-before-feature成功pull --ff-only；核W01第9/10页、用户整层示意及E02户型组合。原B/C统一放在通用楼体中心，重复窗格与户型无关，当前层整层外壳被省略，透明结构也只重复单户。

`building_envelope.py`从原A/B/C米制墙线、窗洞和slab构建B/C各自hostEnvelope；四户组合为两侧A、中间同类原图/镜像，B单元9.60×8.60、C6.10×9.90，南线统一配准。B/C当前单元中心分别[11,8.2]/[9.25,7.55]，不再用通用中心[15.75,4.55]。公共核心/连廊与楼号/门牌映射继续示意，不当完整竣工标准层数据。原W01内衬、平台/阳台不封窗保持。

`building-envelope.js`重复相同开口与分格，当前层只省略真实单元、保留邻户；A与中间户共边按区间裁掉，仅隐藏实际共享段，北侧露出的A侧墙保留。公共楼板分为不重叠区域，仅外露边加板边；楼板顶+.0015对齐当前地坪，上下层和屋顶板边覆盖层间接缝。窗/框远景用批次双面平面，墙与板边有厚度；缺ANGLE合并回退。同层邻户随剖切高度截断；整栋检查恢复真实当前外墙全高并隐藏其他主楼的遮挡，正常全屋/室内/小区恢复邻楼。整栋线框与fit bounds使用完整配准轮廓，原图/镜像同步，世界太阳不镜像。实例重建释放InstancedMesh buffer和独有geometry。

室内墙/门/家具/建筑快照及全部离线烘焙输入与资产保持，无需重烘焙，不能将外壳显示修复称为周边真实日照/GI重算。验证与截图报告见`validation/middle-envelope*.json`和`docs/quality-report/middle-envelope/`。保存账号暂停、夜晚常亮和三维/室内自动曝光保持，release不推进。

本地验证10组（B/C×桌面/390/320/740缺ANGLE-HDR-depth/Windows WebKit），288次实际玻璃面坐标/宽高比较，最大差3.061e-6m（浮点精度）；桌面原图/镜像1/18/24层、1—4栋反复切换及内存稳定通过。环境桌面B104378/C100528三角形、手机89558/85708，绘制对象最多188；新外壳预算120k/200，A仍34004/19184、72/18MiB、切换几何数量稳定。三户型PC/手机6页file离线启动、全部烘焙/PBR、屋顶、门/家具和快照一致通过，无外部依赖、0写入、夜晚常亮和自动曝光通过；Pages10项通过。报告16张实际画布＋2页原图，四宽1280/390/320/740及20资源字节检查通过；前后比较基线ba58538，相机/FOV/曝光0.60完全一致，仅比较图冻结测光，应用保持自适应。真机未验收。

功能92359bc已部署main。公开A/B/C三HTML与Pages装配逐字节一致；B/C×桌面/390手机4页重复原图/镜像、楼层/楼号、当前层和上下层实际窗面、整栋取景、阳台、夜晚常亮/自动曝光、纹理/快照/屋顶和0写入/0外部依赖检查通过，见`middle-envelope-public.json`。公开报告四宽、18张图及20资源逐字节一致，见`middle-envelope-report-public.json`；生成器将JSON固定LF，避免Windows与Pages换行差异。release640878b及历史feature2bbbfe1实际部署元数据保持，见`middle-envelope-deployment.json`。后续记录提交不改变已验应用与图像。

## 三维自动曝光与夜晚常亮（2026-12-02）

用户要求三维夜晚开灯、三维也用人眼自适应，并明确室内夜晚不可关灯。开始main工作区干净，按git-sync-before-feature成功pull --ff-only。原orbit停用回退烘焙、Cycles固定照明和测光，导致逻辑on仍显示暗室；现在透视三维与室内均使用已有烘焙，二维图保持固定曝光。static-lighting只对二维/不匹配门材质回退；三维剖切不把缺天花当成不匹配，墙线/窗洞/家具及全部烘焙资产未改，无需重烘焙。反射仍沿用室内按房间捕获，三维不等待室内probe即可测光。

auto-exposure.configure增加mode；三维中间调目标.46、夜晚曝光.30–1.55、正午.30–1.60、晨昏.30–2.40，室内仍.53及原范围。普通三维按当前户型八角点投影范围测光，整栋/小区用全景测光，避免周边楼体压暗当前房间。三维/室内均active，互切不跳设曝光；模式加入稳定签名、保留450ms照明就绪等待和.42/.65 EV每秒限速。二维仍.87。夜晚updateLighting统一checked/disabled，“常亮”及说明；白天解锁手动开关。旧night/off仅显示开灯不改缓存，恢复顺序先选已保存时段再分发控件事件，防止默认night把旧白天off误改为on。主界面灯状态三维也显示；楼栋/小区按钮下移，避免与新状态重叠。

实际WebGL验证verify-orbit-exposure覆盖三户型×桌面/390手机/WebKit/缺扩展12环境，21362帧最大相邻EV步长0.02535；四时段、夜晚禁用/拒绝旧change、白天手动/模式房间切换、两镜像、屋顶/建筑快照与0写入/0外部请求通过。verify-night-controls用有效schema缓存验证night/off与noon/off、morning/on只读恢复，320竖屏/740横屏无遮挡与键盘、整栋/小区测光通过。原室内曝光/画质/HDR/depth兼容、单HTML及主界面灯控回归见orbit-*.json与night-controls.json。报告quality-report/orbit-exposure.html为24张实际画布、12对同机位夜晚/正午比较，三套户型与桌面/手机均含，修复后曝光稳定，无后期调亮。模拟不代表真机；保存账号仍暂停，正式release不推进。功能4a089ef已部署main，三套HTML与Pages装配逐字节一致；公开PC/390手机A/B/C六页夜晚锁定、白天手动、三维/室内互切、曝光/烘焙/纹理/屋顶/快照/0写入/0外部请求通过，报告四宽度12对/26资源一致，见orbit-deployment/public/report-public.json。原in-app当前C户型已实际reload确认常亮及夜景。

## 先预设方案、后自定义编辑（2026-12-02）

用户要求调整TODO：优先做几个预设好的家装和改造方案，后面再做自定义家装和改造。[TODO.md](TODO.md)新增T07为优先项，包含首批方案清单、固定家装、固定改造与完整方案切换 / 对比 / 验收；T04保留为后续自定义家具，T05保留为后续自由增删墙，均在首批预设验收后启动。T06作为后续自定义的保存配套继续暂停，预设切换不等待账号 / 云同步恢复。首批数量、风格与适配户型待确定；本轮仅更新规划，不实施方案或修改应用。现有曝光 / 照明任务的未提交代码及生成页面保留。

## 三户型启动与效果审计（2026-12-01）

用户反馈main东边套网址显示启动失败，并要求完成后全面审计、修复效果问题并出报告。本轮先以实际HTML分段暂停18秒复现：旧15秒计时在内嵌数据到齐前误报；`startup.js`区分download/scene/first-frame，可见且文档完成后才计图形超时，15秒慢提示、60秒真正长等待提示。后台不消耗计时，真实WebGL/脚本错误保留。补齐context恢复清除failed/error，诊断getContextAttributes为空时安全读取。先行修复提交fe9919f已部署main。

效果审计修正B/C沙发/冰箱/洗烘柜/洗手柜正反面、餐椅和B书房椅；补龙头/灶盘/烟管/滤网/烟机控制条，B烟机与灶具移至侧窗外实墙段。公共家具定位先转向再以实际包围盒居中，C沙发北移15cm，恢复连续通路；C厨房原门洞保持、换另一边向内打开。重算B/C及镜像对应Cycles照明/AO/反射，建筑bake-source未改，C回退manifest按门配置同步。楼层重建释放旧线几何，避免切层累积。

报告脚本`build_visual_audit_report.py`生成`docs/quality-report/audit-20261201/`；图册由`audit-visual-20261201.cjs`采集真实WebGL画布，照明/反射与自适应曝光均稳定后拍摄，不通过后期调亮。保留8类修复和AUD-09门态兼容照明质感差异，不称任意门态同样精细。详细验证/公开验收以`VISUAL_AUDIT_2026-12-01.md`最终记录为准。仅main，release未发布。 功能51a20cb已部署，三HTML与Pages装配逐字节一致；公开六页48灯态、18个稳定曝光机位和报告四宽度/250资源通过。见visual-audit-deployment/public/report-public证据。

## 89B / 65C独立户型与镜像（2026-12-01）

接89A东边套638a286后，按用户追加要求完成89B和65C。`scripts/build_apartment_layouts.py`将复审数据W01第9/10页按外侧尺寸链的锚点校准为米制，独立配置在`src/apartments/{b,c}`，保留墙横平竖直及未标尺寸的估算性质。B为9.6×8.6m、13空间/7门，C为6.1×9.9m、10空间/5门；B129mesh/72组216回退图，C94mesh/53组159图。B/C卧室扩窗保留原900mm内衬墙，C立面两片通高玻璃，B宽幅＋窄列分格；未来阳台/设备台封窗不采用。实黑矩形按x1/y1/x2/y2转录且全部confirmedBearing:false，非结构认定。

`apartment-decor.js`按两套房间独立布置同一Blender资产，闭合台面转角、洗烘洗漱柜、卫浴/衣柜/床头贴墙；桌面/手机资产双LOD保持。门体同interior.js，未更改原A门。源描线重叠合并、门开向和30mm未标净宽估算校正；实际逐门25步扫掠、闭合、家具、80mm网格连续漫游与屋顶覆盖通过。B/C使用原图与东西镜像选项，世界太阳不镜像。楼内中心与周边仅示意，不编造新户号；A西默认1栋1801保留。

每户型单HTML自包含（A57.94MB/B58.47MB/C50.43MB），设置切户型导航到`docs/apartments/b/`或`c/`。B/C不读用A的旧房间/门/楼层配置，账号/保存仍暂停且0写入；Pages装配为嵌套户型文档同步隔离preview存储前缀。生产构建检查各包独立manifest/inputHashes/authoring及chart一致。脚本`bake_apartment_lighting.py`依次灯/太阳/天光与独立镜像太阳，`bake_apartment_cycles.py`用APARTMENT_FAMILY=b/c与APARTMENT_EAST=0/1生成包；actual scene通过export_static_bake_scene.cjs的STATIC_OUTPUT隔离导出。预览构建`--preview-apartments`仅写work中新户型，生产必须完整数据。原西A烘焙不改。

B/C分别134+78、104+60张Cycles基础图，2048建筑/1024家具/256AO，镜像共享对称天光/灯/AO，仅太阳/反射独立；B427面/C313面，4px gutter，四包编码后13320边缘检查通过。实黑转录修正后重新导出bare/A高/手机场景逐字段完全一致（非物理标记不进烘焙），因此仅刷新该非几何plan哈希，见apartment-bearing-scene.json；未跳过生产校验。

验证：apartment-geometry.json、apartment-families.json、apartment-fallback.json、apartment-offline.json、apartment-mirror-regression.json、apartment-residence-regression.json、apartment-render-quality.json；Pages10项、原850模型拓扑通过。手机/微信UA/WebKit均模拟，实际真机未验。
功能提交ee29902已部署main。公开三套HTML规范化内容与本地Pages装配逐字一致（A57,941,244/B58,471,526/C50,431,698字节），报告9资源匹配；桌面/390手机模拟两户型128灯态、室内机位/门/屋顶/原图镜像/跨户型跳转全部通过，0页面或shader错误/0外部依赖请求/0保存写入。见validation/apartment-families-public.json、apartment-deployment.json。首次公开检查的测试脚本在导航未加载完成时访问houseBoot，已修正等待URL和启动对象就绪，完整重跑exit0。release640878b实际内容与Git一致，feature2bbbfe1保持；后续证据提交不改变已验应用。手机/微信UA/WebKit为模拟，非物理真机。


## 89A东边套镜像（2026-12-01）

在main 6472c3a干净同步后实现89A东边套，设置可切西/东，`?side=east&decor=a`直接打开。root镜像同时覆盖建筑、家具、门扇、房间选择与碰撞，相机/房间反射及所在楼栋外壳同步。世界小区、太阳和天空保持原朝向，东侧搬到楼体东端；canonical UV2/134mesh/roof131及原西219图保持。东侧太阳独立以canonical -sun.x计算，新增146张回退太阳/反弹纹理和72张Cycles太阳/反射基底；共享对称天空/灯/AO，构建强制检查hash和chart一致。东侧地址仅显示楼栋/楼层，未假设具体户号；西默认1栋1801。

真实WebGL验证`validation/apartment-mirror.json`：Chrome桌面/390手机模拟/Windows WebKit，西东反复切换、7门闭合/推拉净空/家具碰撞、9房间机位和四时段全部通过，屋顶0缺口、原建筑快照与世界太阳一致、静态照明/反射就绪，0外部依赖请求/0保存写入。截图在work/east-apartment，不称真机验证。用户已追加授权继续89B/65C，此项后续实施中；release不发布。

## 楼号依图复核（2026-12-01）

用户反馈楼号可能标错。开始干净main 78a4455按git-sync-before-feature成功同步，使用pdf技能将G01完整页Poppler渲染4400x4331，并核对指北针、诚业南路/创智街及1—4楼号；既有四张原始标签裁图hash全部与前次记录一致。确认G01北排3/4、南排2/1，P03早期总平同序，当前模型配置正确。E02销售鸟瞰后排3/2、前排4/1，按对应排位观察有2/4差异；图无指北针，未取得销售号/施工号/交付门牌对应材料，不能擅自称已证实改号原因。继续以盖章总平为模型依据，默认1栋1801保留。

实际WebGL小区总览及地理北向俯视检查：四个Sprite标签局部x/z为1[28,34]、2[-28,34]、3[-28,-34]、4[28,-34]，与楼体和下拉定位一致；无脚本/Shader错误。公开main HTML与本地Pages装配内容一致，SHA256 bdc1ba19e4cb47f6733fbf22ebbe72878e546e06e205f7e2fbdcf6c80f4c4b0a。证据`validation/building-number-review.json`；本轮只记录图源差异，未修改应用/几何/烘焙，也未恢复已移除的界面说明。渲染和相机诊断在work/building-labels，不发布为产品视角。


## 默认1栋1801与固定楼栋层数（2026-12-01）

用户要求89A可选楼栋，默认1栋1801；随后明确总层数按楼栋固定、不显示/不可编辑，去掉每层层高、层高模型值说明、最高层资料来源和“已恢复历史自定义楼层”提示。本轮使用git-sync-before-feature检查并pull --ff-only，本地/远程一致。另一个“资料收集整理”任务在同目录工作，其资料/图册文件保持，期间该任务独立提交5c6a798，本轮延续此main，不重复提交它的资料。

`site-environment.json`默认1，`building-profile.json`默认楼栋1/18层/01户。界面提供1—4栋和所在楼层，当前地址在设置/时段栏显示，默认“89A · 1栋1801”。总层数逐栋读profile，构建时将同一层数传给室外场景；当前1—4栋均24层。移除totalFloors/storeyValue/buildingSourceNote/floorCompatibilityNote等DOM和ARIA旧引用，取消totalFloors恢复及restoreFloorLimits，保留固定3m内部模型值。历史floorLevel限到所选栋范围，历史totalFloors/storeyHeight不参与渲染，原记录和其他设置只读恢复保持。01户对应西端模型仍为展示定位，不当作竣工户号测绘。墙/窗/室内几何、太阳和全部烘焙未改，无需重烘焙。

验证：`verify-building-height.cjs`更新为residence-controls，覆盖5视口/引擎、四栋切换、楼层端点、4组历史记录、4种building链接/非法回退和12层替身配置（证明按栋取值并夹紧所在楼层）；0写入/0外部请求、219图/13PBR、屋顶0缺口、建筑快照一致、自适应曝光正常。`residence-render-quality.json`3环境HDR/depth缺失和昼夜回退、单HTML离线通过。`residence-environment.json`桌面/手机/WebKit三环境小区/阳台/四时段/四栋定位/楼层和环境开关通过，Pages8项及124图完整性通过。规范化HTML46,698,357字节，SHA256 `5596ee8bbc940004e03c2c6062b533e177bfb50994359c5836c4b2278ff0b399`。公开验证待本轮提交后补记；只推main。


功能提交`8582e171bca17e0df929c2996855ecb67f3cfee4`已部署main。公开HTML规范化SHA256 `bdc1ba19e4cb47f6733fbf22ebbe72878e546e06e205f7e2fbdcf6c80f4c4b0a`与本地Pages装配一致。公开桌面/手机验证默认1栋1801、四栋切换/楼层端点/总层数固定、删除层高/总层数/资料/旧越界提示、4组历史记录只读恢复、building链接及非法回退、12层替身配置、219图/13PBR/屋顶0缺口/0写入/0外部请求通过，见`residence-controls-public.json`与`residence-deployment.json`。release640878b及feature2bbbfe1与对应Git内容一致、保持未发布。证据提交不改变已验应用，手机/微信UA仍为模拟。

## 三户型资料复审与开发商门窗核对（2026-12-01）

开始于干净main `71f8802`，按git-sync-before-feature成功`pull --ff-only`。逐项核对W01第8/9/10页及H01-H03，建立`references/phmt/plan-review-20261201/`和相同公开副本`docs/library/plan-review-20261201/`。共45页PDF：27页审核内容＋完整W01原始15页＋3销售图；34书签、18组1600×1100 SVG/PNG、38项门窗/洞口CSV、审核数据/来源hash和完整ZIP。使用公开原件，无私人合同照片，付款赞赏码保持。

原图31组实黑、62个手工矩形子区仅转录，均`confirmedBearing:false`；没有结构施工图，不能确认承重/可拆。蓝色外窗/入户门为建筑交付核对项，套内洞口不自动视为供应成品门；规格与责任待正式门窗表/合同。四向立面为开口位置展开，未标窗高/分格只用符号示意；保留原变更前后效果立面。A源方案900mm内衬墙与当前用户去墙修订单独绘示，模型窗顶约2200和层高3000不是开发商尺寸。B/C沿原公示内衬墙，无未来封窗输入。

本次纠正C餐厅北窗为C-W03，左纵向链2600/3100/3500/700；右链5700/2700/1500独立保留。原图与销售C镜像差异写明，不能未经门牌核对套用。资料站tid11/13/14返回未登录无权限，附件未取得。旧floor-plans/room-plans图册不重写历史几何，4库入口、README及ZIP/hash同步指向本次复审。`refresh_plan_review_navigation.py`只更新导航和包装；4套原builder/template保留入口。未修改src、原始文件、3D、plans或烘焙。

重建：`python scripts/build_plan_review.py` → `node scripts/export-plan-review.cjs` → `python scripts/build_plan_review.py --finalize`。原图嵌图在SVG中内嵌dataURI，避免SVG作为HTML img时外部子资源被浏览器抑制导致PDF丢原图。验收脚本`verify_plan_review.py`核对源hash、45页/18附录、PDF原件流与嵌图、门窗/结构ID、正交/尺寸链、镜像、ZIP、公开副本、旧库导航及应用未改；`verify-plan-review.cjs`检查4视口/18SVG/打印页/资源及目录入口。本地最终验证通过：45页PDF全部渲染目视、34书签、18附录页及6页嵌入原图，70资源hash/71个ZIP成员；3类38门窗/31实黑组，4视口1280/390/320/740、27打印页无溢出、18SVG文字边界、48个相对目标与4历史库入口均通过，无页面错误和外部依赖请求。Pages装配8项通过；未改应用/几何/烘焙/赞赏码。证据`plan-review-archive.json`、`plan-review-local.json`。功能提交`5c6a7982bbaab57f8789086e9240f50a922bc960`已部署main，公开72资源逐项匹配、4视口图片/48相对目标/移动排版及18SVG/27打印页通过，4历史库入口与更新后的4个ZIP二进制hash匹配，无页面错误或外部依赖请求。证据`plan-review-public.json`、`plan-review-deployment.json`；正式release未发布。工作区同时有其他会话的三维/居住参数修改，未纳入本次资料提交，保留其现场。后续验证记录提交不改变报告与资料。


## 自适应曝光、晨昏天空与台盆/窗边烘焙接缝（2026-12-01）

用户最新要求覆盖此前“每时段固定曝光”：清晨、黄昏关灯暗，白天开灯亮，改为按实际画面测光。`auto-exposure.js`在室内使用32×18 RGBA8测光，每250ms读取一次实际渲染结果，中心加权并截取18–80%亮度分位；中间调目标0.53。EV域平滑，提亮/压暗最多0.42/0.65 EV每秒，单次dt上限50ms；夜晚曝光0.30–1.35、正午0.30–1.80、晨昏0.30–2.70。既有1/.92/1.04/.86仅作进入室内初值；室外和二维保持旧曝光。灯/时段/房间切换不重置当前曝光，等待照明和反射就绪及450ms稳定后再测光，截图额外render不加速适应；鼠标松开不失效缓存。诊断`houseViewer.autoExposure`。

天空使用原生shader独立色板：清晨暖橙粉朝霞、黄昏橙紫晚霞、正午蓝天白云，保留云开关、夜景、420m天空和原太阳方向/时刻。建筑墙线、门窗、层高、原134mesh/roof131和219张回退图保持。厨房台面及盆腔补充14mm轮廓照明采样，右台面改闭合规则网格、接合处去掉退缩圆角；维持齐平盆口、硅胶收边和现有布局。

固定图集将73个mesh内的433个面单独排布，四周各留4个实际像素，UV指向texel中心；天光/灯具按面降噪后重新扩边，太阳不再模糊，AO同样扩边，避免缩小旧贴图后缓冲不足和过滤旧边不一致。`verify-lightmap-charts.py`检查实际编码后PNG的5196组边缘及图集无重叠。真实网页场景重新导出、Blender/Cycles全量124图，high/mobile独立166800/129805样本，321.7秒；厨房硬质表面sky/lamps/AO采用65mm、normal dot>.98的两次邻域平滑，太阳不平滑；建筑2048/家具1024/AO256采样、16位编码和WebGL1保持。模型拓扑通过。构建约46.7MB，存在首次加载成本；不恢复路径追踪或保存/账号同步，不推进release。本地最终验证通过：adaptive-exposure 5环境40灯态及逐帧EV≤.0325；static 4环境64组合；mouse 5环境80组真实鼠标/触控交互，松开未改烘焙/反射缓存；transitions 4环境8序列1152帧无旧反射，已就绪画面相邻帧亮度连续。building-height 5视口/4旧记录、window4视口32灯态/地坪射线/屋顶/门与家具净空、render-quality3环境及离线单HTML、13PBR/219图/0外部请求/0存储写入均通过。Pages8项、850份实体拓扑、124图完整性、433面5196gutter编码后比较通过。新增报告102组204画布、2张并排图，1280/390各102组选择与208资源内容检查通过。最终规范化HTML46,700,072字节，SHA256 `8d34d1c73ff959a7f5134bbbbff8dcfd4df97be65ad324b506685fb8c1a17016`。厨房65mm平滑仅作用sky/lamps/AO、normal dot>.98，实际近景已复核纹路消除、盆/台齐平；太阳与曲面高光法线保留。手机/微信UA/WebKit为模拟；公开部署待推送后补记。


功能提交`4ba5c3f503e1970976fa7f139a1157dd2ba6638f`已部署main。公开HTML规范化SHA256 `9cc655d40b59fa47975058a3344947d0dfd17e866db5bc2f1194b28eb3a00f8f`与本地Pages装配一致（46,700,148字节）。公开Chrome桌面/手机16灯态、卧室/客厅切换、鼠标拖放/缓存、逐帧EV、三模式/旋转、219图/13PBR/0写入/0外部请求通过；公开对比页1280/390各102组及208资源按二进制或LF规则匹配。证据`adaptive-exposure-public-pc/mobile.json`、`atmosphere-report-public.json`、`atmosphere-deployment.json`。release仍640878b、正式HTML哈希3e0c591f…，feature仍2bbbfe1、HTML哈希bc53f107…，均逐字节匹配对应Git，未正式发布。后续证据提交不改变已验应用、烘焙或画布；真机微信未验证。

## 窗高、齐平地坪与固定层高（2026-12-01）

用户要求落地窗高度根据图纸再对齐、修复地面衔接，并根据现有资料将层高固定。开始干净main a293e60已按git-sync-before-feature成功同步。重新目视指定专题册第12页/原W01第8页调整前后立面、G01总平局部及G04：未取得标准层高或完整窗高直接标注。G01三/四号楼±0.00至女儿墙+73.69、楼梯间+76.49不是标准层高，未用总高除24冒充层高；W01平面2900是水平尺寸。三层调整后窗高图像约107—108px、层间148—149px，约0.725比例；按现有3.00m层高对应约2.15—2.20m，采用窗顶2.20m作比例建模值，明确非施工标注/实测。依据与hash在`validation/window-height-source-review.json`，原始公开文件不改。

`building-profile.json`固定3.00m项目模型层高，另列室内净高2.80m；模板移除storeyHeight滑块和恢复字段，updateFloor直接使用统一固定配置。历史自定义层高不影响当前渲染，原localStorage记录保持只读，其余楼层/门/材质设置沿既有规则。`plan-layout.json`v15窗顶2.20m，bottom=-0.0235m，使25mm下框顶与地板+0.0015m齐平；旧窗底+0.05产生48.5mm竖向缺口。新增[-.04,0]×[3.50,5.85]m地板回口填原40mm水平空隙，使用living地板同材质与世界UV，显式房间照明归属。`interior.js`在房间外4cm回口保留living材质；bake_lighting/daylight_transport包含回口接收体与房间传输，不以明亮无烘焙条遮缝。玻璃碰撞、宽窄分格及900mm窄列横框保留，窗下墙/窗台/跨洞踢脚线不恢复。

浏览器重新导出134mesh/roof131，回口为第120号接收体，73组219张回退图；完整bake_lighting106.1秒、solar232.7秒、sky11.6秒。实际毛坯/A桌面手机导出后全量Cycles124张照明/AO/反射；生产构建过期校验不放宽，所有导出预览仅work/window-height。当前三维对应SVG/PDF/PNG、两套图册A注记与镜像/下载一并更新；平面墙线/门洞/其余窗和阳台平台开放保持。验证与公开部署待本轮收尾补记；仅main，不推进release。以下此前2.30m窗顶、近地面悬空框及可调层高记录由本条覆盖。

最终Cycles243.7秒，全量124张固定照明/AO/反射，家具high/mobile149722/112727样本。规范化应用41701586字节，SHA256 `287e8f4be596f6a39e1348af857c3bee262c29475ff7ac51cd19596ef8163ea4`。生产71个可见建筑uv2与实际导出完全一致（另两块重复floorFill原本隐藏）。`window-89a-local.json`4视口各30条地板采样均有连续支撑，回口顶/主地板顶/下框顶均+0.0015m、无水平空洞、世界木纹UV连续、living材质匹配，原墙/窗台/踢脚线射线无遮挡。4视口32灯态、门/家具/屋顶0缺口/0写入通过。`building-height.json`5环境及4组历史设置恢复通过，历史3.5m层高仍渲染为3.00m，localStorage原记录不变；楼层/总层数原兼容规则保持。PC/手机/HDR-depth缺失/Windows WebKit共64固定状态、画质回退、单HTML离线及Pages8项通过，均为模拟，非真机。

8＋38页PDF已全部渲染目视，图册两套204资源、4视口交互及下载、ZIP/hash/书签通过，B/C原图数据保持。对比页增加窗框/地板近景，桌面/手机×室外/室内/近景×正午关灯/夜晚开灯24张真实WebGL前后图，以a293e60为基线，无后期调亮，另1张原立面；25资源hash和双宽各12选择/链接通过。实际新近景确认下框贴地、木纹连续，未恢复窗下实体墙。公开验证待推送后补记。

功能提交`de0ab34b39fb16179f08076b23a0b70048954f6a`已部署main。`window-89a-public.json`公开4视口地坪120采样零空洞，主地板/回口/下框顶齐平、世界木纹UV连续、living材质一致，4视口32灯态/219图/13PBR/门/家具/屋顶0缺口/0写入通过。`building-height-public.json`5环境和4组历史设置恢复通过，历史3.5m渲染为固定3.00m，原记录不写回；第一次测试关闭浏览器时提示框处理器产生竞争，已在关闭前注销处理器并全量重跑exit0。`window-89a-report-public.json`25资源hash、双宽各12组合/链接通过；两套图册204资源公开匹配，4视口切换/下载通过。公开应用规范化SHA256 `452f9cf9a98b46ec442fd1810b325ade735140864f8606901f186e6eb32641be`与本地Pages装配一致，复原SVG/PDF/PNG内容匹配，汇总见`window-89a-deployment.json`。release640878b和feature2bbbfe1保持；后续证据提交不改变已验应用、图纸或烘焙。

## 89A客厅拆除窗下墙，图纸同步（2026-12-01）

用户再次明确“修改后的立面为落地窗，需要拆除墙面改成落地窗。图纸也要进行修改”。本轮按此最新指示覆盖此前保留900mm内衬墙的模型要求，移除客厅窗下墙/内衬墙、木窗台和残留悬空踢脚线，玻璃通至近地面。宽玻璃＋北端窄列上下分格、镜像方向和原横向洞口保持。原始公示PDF、嵌入立面图及历史文字不改，`window-89a-source-review.json`明确当前采用用户修订；不继续将原文内衬墙表述用作阻挡拆墙的模型规则。生活阳台和南北设备平台不封窗，B/C保留原资料表达。以下条目的保留矮墙要求已被本条覆盖。

开始时工作区干净main bd789d6已按git-sync-before-feature成功同步。`plan-layout.json`v14移除lining节点；模板不再生成矮墙接收体，玻璃有独立薄碰撞体防止漫游穿出。`interior.js`平面去掉衬墙填色，`decor-preset-a.js`去掉窗台及跨洞踢脚线。`redraw_plan.py`更新当前三维对应SVG/PDF/PNG。`floor-plans`目录A默认选择“当前落地窗修订”，清除旧窗下墙粗线，改三线玻璃符号；保留原窗和未来封窗资料切换。`room-plans-2025`A整套、所有房间局部及镜像去掉衬墙符号。两套图册的18＋68SVG/PNG、8＋38页PDF、ZIP/manifest和公开副本均重生成；原件hash保持，未新增私人资料输入。

新浏览器快照133mesh/roof130，72组216回退图。依次完整bake_lighting（104.2秒）、bake_sun（solar226.5秒、sky10.8秒）。实际毛坯/A及手机场景导出并全量Cycles重算124张照明/AO/反射；发现残留踢脚线后又完整重导场景、重算固定照明，建筑快照不再变化。最终数据和公开验证待本轮收尾补记。所有中间文件在work/window-89a-open，未创建子代理或新会话，仅main，不推进release。

最终Cycles250.0秒，全量124图，家具high/mobile独立149722/112727样本；生产70个可见建筑接收体uv2与导出逐项一致（另两块重复floorFill原本隐藏）。最终规范化应用41625635字节，SHA256 `22d1cdce75c8ecbd463d2a9cd258ea48a33ad6cadb342ac64c0b26bc9fafa3b1`。4视口各28条真实场景射线确认玻璃下部/旧窗台/踢脚线无实体遮挡，玻璃碰撞体存在；4视口各8昼夜灯态、门扫掠闭合/家具通行/屋顶0缺口/0写入、PC/手机/缺HDR-depth/WebKit共64固定状态、画质回退、单HTML离线、850份家具拓扑、Pages8项通过。两套图册204个资源及视口交互/下载通过，8＋38页PDF全部渲染目视、布局无溢出、38书签、ZIP和hash校验通过；B/C图纸数据与bd789d6逐项一致。手机/微信UA及Windows WebKit均为模拟，非真机。

报告`quality-report/window-89a.html`以bd789d6保留矮墙的版本为基线，16张同机位/曝光实际WebGL画布及1张源立面直接对照；最终图已目视确认玻璃下部通透且没有横跨踢脚线。17资源hash和1280/390各8切换/链接通过。公开验证将在推送后补记。

功能提交`2cbe0b35cf27df65ff810024edef595af5534114`已部署main。`window-89a-public.json`公开4视口各28条射线共112条零实体遮挡，确认旧窗下墙、窗台和踢脚线已移除；玻璃碰撞、分格、216图/13PBR、各8灯态、门/家具/屋顶/0写入通过，无页面错误或外部依赖请求。`window-89a-report-public.json`17资源hash及1280/390各8组合和链接通过。两套图册`floor-plans-public.json`58资源、`room-plans-public.json`146资源公开内容匹配本地，4视口切换/镜像/下载/布局通过。`window-89a-deployment.json`记录两库哈希清单及公开应用规范化SHA256 `c9d2cf1e66d35263a80b1be9d4639d84a4df8b59e028be5314e7c3739416822b`与本地Pages装配一致，复原SVG/PDF/PNG匹配；release640878b、feature2bbbfe1保持。后续证据提交不改变已验应用、图纸或烘焙。

## 按指定专题册纠正89A客厅窗分格（2026-12-01）

用户指出上一版修改不对，明确以`references/phmt/window-change-2025/window-change-dossier.pdf`中“外窗：89方边套户型，客厅900mm高窗台窗户变更为落地窗”段落图纸为准。已直接检查专题册第12页/W01第8页，提取调整后立面IM63.jpg（613×445），并记录`validation/window-89a-source-review.json`。上一版的三等分及整宽900mm横框与图不符，本轮纠正为一块宽幅通高玻璃＋一列窄窗上下分格，中横框只在窄列。原东边套外侧正视左宽右窄，当前西边套镜像后左窄右宽，窄列位于平面北端。同页文字要求的900mm高内衬墙保留。图面宽窄约2:1为比例近似，窗净宽/完整窗高/节点厚度未标尺寸，沿用既有近似洞口，不声称已取得厂家深化节点。生活阳台与南北设备平台仍不封窗。

本轮开始干净main按git-sync-before-feature成功同步，基线6d0a2e3；`plan-layout.json`v13记录指定来源/页码/镜像，模板支持局部横框。窗宽2.35m、洞口z=3.50–5.85m及其他墙线/门洞/窗/屋顶轮廓/太阳预设保持。复原SVG/PDF/PNG和公开副本同步。浏览器houseBakeSource导出新快照134mesh/roof131后，依次全量bake_lighting、bake_sun(solar+sky)，仍73组/219回退图；实际毛坯/A桌面手机场景导出后全量Cycles重算124张照明/AO/反射（249.2秒），没有复用旧反射。建筑2048/家具1024/AO256采样，家具high/mobile独立149722/112727样本；71个可见建筑uv2与实际Cycles导出完全一致（两块重复floorFill原本隐藏）。

本地数据/固定照明16状态及16位编码通过；4视口各8灯态、窗宽窄分格/局部横框/900mm衬墙/平台开放、门扫掠闭合/家具通行/屋顶0缺口/0写入通过。PC、390手机、缺HDR-depth、Windows WebKit共64固定状态，画质回退、单HTML离线、850份家具闭合拓扑及Pages8项通过；模拟不能称真机验证。证据为`window-89a-data/local/static/render-quality/offline.json`、`static-bake-data.json`与`rebuild-topology.json`。

`quality-report/window-89a.html`已改为本轮纠错对比，直接展示指定原图与镜像，16张前后实际WebGL画布以6d0a2e3错误分格为基线，PC/手机、室内/室外、正午关灯/夜晚开灯，同机位与曝光，无后期调亮。17资源hash、1280/390各8切换与链接通过，见`window-89a-report-local.json`。最终复原图和外窗画面已目视。构建规范化41647082字节，SHA256 `b56f4b090d84c6bdbad7f8510f2a32b7aff9e5189fe33dc75e528fc260b7973a`。本轮仅推main，公开验证结果见下；release与feature保持。以下上一版记录保留历史语境，不代表本轮正确分格。

纠正提交`41684d025c662d0351a23e2c3f9e9aa1235eea58`已推送并公开部署main。`window-89a-public.json`确认公开1280/390/320/740四视口各8昼夜灯态、宽玻璃无中间框/北端窄列局部横框、900mm衬墙/平台未封、219图/13PBR/屋顶/门/家具/0写入通过，无页面错误或外部依赖请求。`window-89a-report-public.json`17资源hash、1280/390各8选择及链接通过。`window-89a-deployment.json`确认公开应用规范化SHA256 `17864d7a039cab7553870efb4f31a29d1aa9d6727b231491c18a917d525e0157`与本地Pages装配一致，复原SVG/PDF/PNG公开内容相同；release仍640878b、feature仍2bbbfe1。随后证据提交仅更新验证记录，不改应用、图纸或烘焙。

## 89A客厅落地窗方案整合到三维（2026-12-01）

用户要求按提供的落地窗修改方案修正89A，明确设备台和生活阳台封窗是未来可能方案，暂不考虑。干净main c3361b3经git-sync-before-feature快进同步后，按W01第8页只改`west`墙第一扇客厅窗：外玻璃从近地面0.05至原窗顶2.30m，内侧保留0.90m高实体衬墙；3列框/0.9m横档参考立面近似表达。窗宽2.35m、洞口z=3.50–5.85m不变，普通窗/门洞/墙线/尺寸链/朝向/太阳预设保持。120mm衬墙厚、50mm外框深和近地面/窗顶位置均为建模假设，不称已取得竣工节点。生活阳台、南北平台保留开放围护，阳台已确认全高侧墙/屋顶/顶灯保持。

`src/plan-layout.json`v12记录windowScheme出处/节点假设；模板按opening元数据分层生成衬墙、玻璃和框，边竖框与顶横框限制在洞口内，避免外墙共面闪纹。`interior.js`平面符号区分内衬墙/外玻璃；`decor-preset-a.js`只为保留衬墙作木窗台帽，移除该窗旧内层重复框；材质clone shader钩子和uv2沿用。`redraw_plan.py`同步SVG/PDF/PNG及内衬墙标注，未来封窗不添加。

几何新快照135mesh、roof132，仍73组219回退图；通过浏览器houseBakeSource导出，依次完整bake_lighting/bake_sun(solar+sky)。实际high/mobile毛坯/A导出后全量Cycles2048/家具1024/AO256重算124图，不复用反射。`bake_static_cycles.py`屋顶接收面用snapshot的roof标记替代硬编码130。导出预览仅work/window-89a/bootstrap，生产构建过期保护未放宽。最终验证与main公开部署待本轮补记，release不推进。

最终Cycles248.9秒，high/mobile家具独立149722/112727样本；完整219回退图及124固定照明/AO/反射校验通过。最终生产71个可见建筑接收体的uv2与实际导出逐项一致（两块重复floorFill本来隐藏），灯光/太阳/天光顺序生成，G/B夜灯保留。`window-89a-data/local.json`确认只改west第一窗、平台未封、900mm衬墙及外框分离/不跨洞口、4视口/32状态/屋顶0缺口、门扫掠/闭合/家具通行/0写入；`window-89a-static.json`PC/390手机/缺HDR-depth/Windows WebKit共64固定状态及自定义门/材质/顶回退通过。`window-89a-render-quality.json`画质、昼夜与扩展回退通过，`window-89a-offline.json`单HTML离线通过，Pages8项通过。均为模拟，不称真机。

`scripts/compose_window_89a_report.py`发布`quality-report/window-89a.html`，16张前后实际WebGL画布同机位/曝光，无后期调亮；室外/室内、桌面/手机、正午关灯/夜晚开灯组合。`window-89a-report-local.json`16图hash、1280/390各8选择和链接通过。旧窗框在外墙面共面条纹已在本轮修复并全量重新烘焙；最终普通截图目视确认。构建规范化SHA256 `da4dbbdec488d7ffc3196e10780e94b1d0e45a4015d650bfe48b6762c1dfff4d`，41642881字节；待推main并补公开验证。

功能提交`d8746548f4107edc937cd9ca16213137fb6ee535`已部署main。`window-89a-public.json`公开1280/390/320/740各8昼夜灯态及窗体分层/无共面跨洞、219/13PBR/屋顶/门/家具/0写入/无JS错误和外部依赖请求通过。`window-89a-report-public.json`16图hash、双宽各8组合/链接通过。`window-89a-deployment.json`main公开规范化应用SHA256 `da9edb58022d701b5c9d6b1343fbbeb889827e64a2df3d50a2403efb1f29a367`与Pages装配一致，复原SVG/PDF/PNG公开内容与本地相同；release640878b及feature2bbbfe1保持。后续证据提交只改记录，不改已验应用/几何/烘焙。

## 2025落地窗全房间重绘，暂不封阳台/设备平台（2026-12-01）

用户进一步要求按落地窗方案重绘所有房间，并明确先忽略设备平台、生活阳台封窗。干净main按git-sync-before-feature成功快进同步99012f9后，在`references/phmt/room-plans-2025/`新增当前交付，公开副本`docs/library/room-plans-2025/`。`layout.json`为本轮二维绘图源：外侧分段尺寸转录W01（A6200×12500、B9600×8600、C6100×9900mm），内部线位按W01近似描图并明确不作房间净尺寸。`build_room_plans.py`生成A/B/C整套图、31个房间/开放空间局部及整套位置小图，原图方向/左右镜像共68SVG；`export-room-plans.cjs`导出68PNG和38页PDF，finalize加入38书签并打包/校验公开副本。

只输入W01第1/8/9/10页，不采用W06封窗方案/样式/尺寸。A客厅、B/C主卧外窗为2025变更，内侧900mm高内衬墙以符号标记，厚度不推定；阳台及北/南设备平台为原开放围护，独立图仅表达范围，未加封窗。修正旧概览把空心双线墙误当窗、把阳台外缘误当窗等问题，补出A书房北窗、B厨房及卫生间/书房分开的北窗、C厨房侧窗。A阳台两侧全高实墙与原有确认保持。分房间色块/绿色虚框仅观察区，不用于面积或墙线推定；未标完整门型不补造厂家配置。

当前入口接入README、资料总目录及既有三资料库；旧综合图册作为历史资料不覆盖，原PDF/方案/审批状态边界保留。无私人合同或未脱敏文件输入，付款码保持。本轮不修改src/plan-layout.json、3D几何/门型/家具/朝向/应用HTML或烘焙，无需重烘焙；仅main不推进release。验证入口`validation/verify_room_plans.py`、`verify-room-plans.cjs`，证据`room-plans-*.json`。

资料提交`455f45b6f9efc98fc4da47bf6296bb720858aaa4`已部署main。新图册146个下载/预览资源、历史图册58、基础库46、窗改库57，合计307资源公开内容与本地匹配；1280/390/320/740视口31空间/8筛选图向状态与全部下载链接通过，68张SVG文字在图面内，38页PDF无溢出且有38书签。全38页渲染目视复核及源尺寸链/正交墙线/无W06输入/开放围护/无净尺寸推定验证通过。桌面及390微信UA本地viewer219图/13PBR/屋顶0缺口、建筑快照/付款码保持，Pages8项通过。证据`room-plans-public.json`、`room-plans-history/base/window-public.json`、`room-plans-archive.json`、`room-plans-viewer-local.json`及`room-plans-deployment.json`。release640878b、feature2bbbfe1保持。后续记录提交不改变已验应用或图纸内容。

## 全户型与窗改整理（2026-12-01）

用户要求按现有资料重新整理所有户型，重点关注窗改。干净main已按git-sync-before-feature成功快进同步。逐页目视核对H01/H02/H03、W01第1/8/9/10页及W06全部13页；`references/phmt/floor-plans/`为新资料示意源与产物，`docs/library/floor-plans/`为公开副本。`plans.json`为W01图面像素坐标，明确非米制实测布局；正交线位/门洞仅作资料示意，不替换`src/plan-layout.json`。`build_floor_plan_catalog.py`校验5个原件哈希、裁图、生成目录/打印页/18张SVG；`export-floor-plans.cjs`用Chromium导出8页PDF/18张PNG，再`--finalize`产ZIP与哈希。左右镜像不翻转文字，三资料状态可切换且下载随之更新。

A=89㎡边套、B=89㎡中间套；2025的65-A与2026的65-C/销售C统一归C。2025 A改东西向客厅侧窗，B/C改南向主卧（避难间）外窗，三类内侧仍设900mm内衬墙。2026另封生活阳台/南设备平台，社区汇总A选方案4、B/C选方案2；两种封闭范围都保留，不能仅凭方案号定范围。B/C两段之间外立面墙体保留；北平台不纳入南侧封窗。W06采用西向示例，A/B与W01相反，C与H03相反。A方案4 W06 p5标总高2300，上1350/下1000=2350，p3只封阳台是1300+1000=2300；未擅自修正，需厂家答复。

图册有原件摘录、所选样式分格尺寸与页定位，附审批/竣工/范围/尺寸缺件。优先新增B仅为后续适配次序，T02.1资料准备完成，T02.2–4及B/C三维未实施。旧资料库增加互链，原件/PDF保留；未读取私有合同照片，未改3D应用/几何/朝向/门型/家具/烘焙。

本地`floor-plans-archive.json`校验5原件、18SVG/18PNG、8页PDF中文提取、58个ZIP成员及源文件/应用/模型/烘焙保持；逐页渲染目视复核完成。`floor-plans-local.json`58个下载/预览资源及1280/390/320/740视口各9组版本切换、镜像下载、3组原图展开/链接无溢出/JS错误/外部请求；旧两资料库103资源及分类/搜索/互链回归在`floor-plans-window/base-library-local.json`。`floor-plans-viewer-local.json`桌面与手机微信UA模拟219图/13PBR/屋顶0缺口/建筑快照/付款码保持，`build_house.py`重建无Git内容差异，Pages8项装配通过。模拟非真机；公开部署待本轮推送后补记，仅main。

资料提交`c95d4b536ee2466fbcb54a0721afff535bd21859`的Actions 46550043904成功，公开`/preview/main/library/floor-plans/`58资源及四种视口切换/下载/原图展开通过。旧两库103资源与分类/搜索/互链同时通过；公开应用PC/390微信UA模拟219/13PBR/屋顶0缺口/建筑快照无外部请求、付款码保持。main公开应用规范化SHA256 `4f882126f562574e4e668767047934ac247f632307d40d49fbc9353add63bcbe`与本地Pages装配一致。证据`floor-plans-public.json`、`floor-plans-window/base-library-public.json`、`floor-plans-viewer-public.json`、`floor-plans-deployment.json`。release仍640878b、feature仍2bbbfe1；后续证据提交不改变已验资料或应用。

## 客厅落地窗变更资料专题（2026-11-30）

按用户要求查找曾修改的客厅落地窗方案并入库。干净main按git-sync-before-feature快进同步后，从phmt.site公开门户取得2025年8月25日开发商署名公示的5张全文截图、15页《外立面优化提升方案》、1页未填确认书及6页公证指引，另取8月23日汇总票数图和2026年13页阳台/设备平台封窗选项。共6组/10个公开源文件/41页或张；`references/phmt/window-change-2025/`为源，`docs/library/window-change-2025/`为公开副本。`build_window_change_catalog.py`生成41张预览、45页带书签专题册、ZIP、CSV与哈希目录；旧19份/24页基础册保持独立，L03从未核验线索更新为已归档并链接专题。

W01第8页是89㎡边套东西向客厅900mm高窗台窗改落地窗前后立面，第9/10页是89㎡/65㎡中间套南向卧室。公示明确内侧设置900mm高内衬墙，不能理解为室内全高通透；变更最终以规划批复意见为准。本轮未取得规划变更批复、完整公证书或最终外窗竣工节点。公众号原链接直连触发环境验证，未绕过；资料明确为开发商署名附件的社区转载，社区票数及会谈不冒称部门批复。2026封窗是另一事项，W06单列。

配套W03示例签名、人像、账号/业务记录与W05右侧个人批注栏已真正删除并栅格化重建，无隐藏文本/原对象；所有源PDF清理元数据。下载原件/网页/OCR仅`.local/`和`work/`，不提交。付款赞赏码保持。没有据公示修改房屋几何、应用HTML或烘焙。仅推main，不推进release；验证入口`verify_window_change_archive.py`与`verify-window-change-catalog.cjs`，结果在`validation/window-change-*.json`。

资料提交`82d67ab2ac75b7f50ec261baf9aa78ec587cc87f`已部署main。公开专题57资源和基础册46资源（合计103）全部哈希一致，1280/390/320/740视口的6组分类、41预览展开、下载/册内页码和相互入口通过；基础册19份/六类/搜索保持，无溢出、JS错误或外部资源请求。45页/10书签/56个ZIP成员及源PDF元数据/脱敏无隐藏文本验证通过。首次基础册PDF返回503，重试后通过；不是文件缺失。证据`window-change-catalog-public.json`、`window-change-base-catalog-public.json`与`window-change-deployment.json`。应用HTML、建筑快照及付款码Git对象保持；release640878b和feature2bbbfe1保持。后续证据提交只更新记录，不改变已验证资源。

## 资料隐私清理（2026-11-30）

用户要求检查全部资料、脱敏并移除高风险合同性质文件，随后明确赞赏付款二维码保留。高风险早期`references/apartment-original.jpg`包含签名、指印、合同用章及背景二维码，已撤出公开文件，仅在Git忽略的本地私有目录保留；引用改为复原平面图。G01图框姓名、G04联系人/电话删除后栅格化重建为无隐藏文字/表单/附件/元数据的公开PDF，改用`G01-asbuilt-plan-redacted.pdf`与`G04-design-tender-redacted.pdf`。预览、`catalog-redacted.pdf`、`phmt-drawings-redacted.zip`、CSV/JSON与网站副本统一重建，旧路径列入`scripts/privacy-blocked-paths.json`防回流。姓名号码不写报告，赞赏码原文件hash及内嵌保持。

检查范围与分类处理见`context/PRIVACY_REVIEW.md`；本地OCR/原照/未脱敏PDF及历史备份只在忽略目录。G01源哈希更新到building-profile/site-environment和楼层证据，建筑几何、光照、219图不变。已清理3分支/2标签、重写100提交，移除17路径/9内容对象并用lease原子更新远程，本地两个工作区安全同步。46个公开资源哈希及29个旧入口404通过，正式/main赞赏码均保留；580个视频抽样帧未发现额外个人字段。**旧提交合同直链仍HTTP200，需要GitHub Support清理不可达对象/缓存，本地已备好申请说明；不能宣称GitHub及互联网彻底删除。** 不要将旧备份/其他旧克隆推回远程。未整体发布main到release。

## 小区/街道地面深度争夺修复（2026-11-30）

用户报告环境地面闪烁。同步干净main后隔离实际WebGL地面：纹理地面局部y=-.21，旧2km平台顶面=-.26，仅差5cm；旧平台仍visible且在整个纹理区下方。相同机位分别显示/隐藏旧平台，24位深度缓冲下已复现旧底板红色诊断像素穿出绿色纹理地面，移动方向小偏移时穿出区变化。此前把道路/标线合在一张纹理仍不够，遗漏了全局平台。

`environment.update()`环境开启时隐藏旧platform，仅plan/关闭context时恢复；`site-context.js`新增8三角形外围环带，与680×520纹理矩形共享边界，内部留空、同高度相邻，不靠额外高度差/polygonOffset遮掩。地面随环境整体平移，因此四楼号/楼层不会错位。只改室外地面，建筑快照/太阳/家具/固定照明AO反射烘焙和曝光保持，无需建筑重烘焙。

`verify-ground-flicker.cjs`对before(main9d44755 HTML)与after真实WebGL隔离：PC960、390触屏微信UA、740缺ANGLE/HDR/depth、Windows WebKit4环境×36视角(near .04/.15/.8，距离300/600/900/1300，各3个方向偏移)；144帧after地面内部的旧底板穿出像素均0，before四环境均复现。4楼号×1/18/24层×4环境的132采样/组无内部重复覆盖和空洞，拼接边界只共享边不视为面积重叠；真实鼠标拖动昼夜、环境关闭/plan回退通过。诊断色只在测试中替换材质，不进产品。证据`ground-flicker-before/after.json`，同机位诊断和普通图由`compose_ground_flicker_report.py`发布至`quality-report/ground-flicker.html`。

本地环境5环境28画布回归、画质扩展回退、单HTML离线与Pages8项通过；219/13PBR、屋顶0缺口和建筑快照保持，无JS/Shader错误及外部请求，保存仍暂停。环境预算34004/19184三角形、178绘制对象，纹理72/18MiB保持，反复切换几何内存稳定。12张报告图逐字节hash与1280/390各6种切换/链接通过。构建41,628,867字节，规范化SHA256 `64c1657d4e21432726667b9dee40915194817e51c92d791d6c03b10f81fa3c1d`；本轮建筑和太阳/烘焙hash保持。仅main。

地面修复提交`e474524`已公开部署main，HTML规范化SHA256 `f3cf3634e59d13031dcc2318652cd0e24b2fa1d23939eef521388884882dd232`与Pages装配一致。`ground-flicker-public.json`四环境/144诊断帧旧底板穿出均0，48组地面覆盖(6336采样)无内部重叠和空洞、真实鼠标昼夜及模式回退通过；`ground-flicker-report-public.json`12图hash、双宽各6选择/链接通过。公开截图work/ground-flicker/public；部署记录确认release329dd49及正式HTMLhash3e0c591f…保持。后续证据提交不改应用。

## 小区、街道与天空远景整合（2026-11-30）

用户要求结合资料建模小区和周边、接入天空球。同步干净main后新增`src/site-environment.json`与`site-context.js`，G01为四幢24层/两排两列、附属用房和路网的布局依据；轮廓沿用用户整层示意、3m层高仍可调，间距/外立面概化。N02参考西侧11栋公租房历史方案、南侧火炬小区/北侧冠新佳苑方向，另有东侧体量，共42幢周边概化建筑。诚业南路、创智街、火炬大道与北侧道路、内部消防路及园路接入；北侧道路不擅自将仁荣街与旧图彩霞路认定更名。E01图中文字为璞誉宸庭、E03面积/层数冲突，均不采用。源hash由构建器校验，说明在`context/SITE_ENVIRONMENT.md`。

主界面新增“小区总览”，保留整栋/平面/室内/阳台；楼层区新增1—4号楼西端定位选择，URL支持`?building=1`等。未确认89-A楼号时暂按3号楼，界面明确是定位示意；不写入保存。切换只平移环境，原户型相机、墙线、门与家具保持。普通户型剖视隐藏本栋上部外壳，整栋/小区/室内恢复，避免上层外壳挡住户型。总览近裁切.8m、整栋.15m，回户内.04m。地面道路/标线/园林用同一2048纹理表面避免远景z-fighting；树木和阳台等仍是三维，缺ANGLE扩展合并几何回退。

环境保留420m天空球、现有云/太阳/月亮星空，新增2048×512方向一致的连续城市/山体与夜景图层。随绝对视点高度修正，高空总览淡出这层远景，以三维地面为主；不是360实拍。四时段太阳方向/时刻和室内曝光、所有固定漫反射/AO/反射烘焙保持，新环境作为背景与动态反射回退场景；外围体量不投射当前局部太阳阴影，不宣称是真实采光分析。户型133mesh/219纹理快照保持，无需重烘焙。构建仍单HTML，不增加地图/瓦片/CDN请求。

本地`site-environment.json`通过5环境（PC1440、390/320手机微信UA、740横屏缺ANGLE/HDR/depth、Windows WebKit）28张画布、四楼号及1/24/18层、四时段、三模式、环境/云开关和无遮挡控件；219图/13PBR/屋顶0缺口/建筑快照保持，0存储写入，无JS/Shader错误及外部请求。`site-environment-budget.json`环境桌面33996/手机19176三角形、177绘制对象、纹理估算72/18MiB；10次楼层/定位切换后几何内存稳定。预算含该层mipmap，不含室内资源/渲染目标；真机性能待验。

`site-environment-floors.json`含4组历史楼层只读恢复；`site-environment-lights.json`主灯控6环境、旧明确灯态恢复/时段规则通过；`site-environment-render-quality.json`画质与HDR/depth回退通过；`site-environment-offline.json`带家具单HTML离线、Pages8项装配通过。模板近裁切户内.04/整栋.15/小区.8，far小区2400避免外围被裁断、户内/反射保持1000。道路/标线改单地面，手机1024/桌面2048；天空手机1024×256/桌面2048×512。此前该节2048描述以此双档为准。

`scripts/compose_site_environment_report.py`发布24张真实WebGL图、16种选择，路径`quality-report/environment.html`；阳台前后同机位/方向/FOV/曝光，基线main1c49b68，无后期亮度调整。`site-environment-report.json`24图hash、桌面/手机各16选择和链接通过；源图在work/site-environment，发布副本已入docs。构建41,627,852字节，规范化SHA256 `8abdbe1f06b9a82c48163ab3d64cb957d2efa49ddf1f9dcc51689ecc9db170a4`。只推main，release保持。

功能提交`05c61a4`已部署main，公开规范化HTML SHA256 `7586c81ed649a599e1c20581fc7993e761f6939e9a953c3e3fc37b07bc6ea91c`与Pages装配一致。`site-environment-public.json`同样5环境/28画布、四楼号、三楼层/四时段/模式/开关与0写入/无错误/无外部请求通过；219/PBR/屋顶/建筑快照保持。`site-environment-report-public.json`24图hash、1280/390宽各16选择/链接通过。实际公开截图在`work/site-environment/public/`。`site-environment-deployment.json`确认release仍329dd49、正式HTMLhash3e0c591f…、feature历史预览保留。后续证据提交不改已验应用与烘焙。

## 建筑与户型资料全部入库（2026-11-30）

用户认可2026-11-26采集的全部19份原件，要求整理入册并建立资料目录。干净main按Skill快进同步后，将原件逐字节归档到`references/phmt/drawings/files/`，G01—G04/H01—H03/P01—P04/E01—E03/R01—R02/N01—N03编号保持；4份PDF共6页、15张图片。官方2026年竣工总平与2022年规划、销售示意及西侧公租房分别标注，6条未取得资料线索仍单列；不把平台户型称开发商首发，不把招标公告称完整设计图。

`references/README.md`为总目录，`references/phmt/drawings/README.md`为本批明细；`scripts/build_reference_catalog.py`读取manifest、校验原件hash、渲染缩略图、生成可搜索/分类图文目录、24页带目录/书签/页码跳转的PDF及ZIP/CSV。公开副本在`docs/library/phmt-drawings/`，main路径`/preview/main/library/phmt-drawings/`；根README、仓库展示首页和小区资料页增加入口。旧work候选包保留，未提交工作目录或下载凭据。未修改应用HTML、几何、模型或烘焙，无需重建房屋/重烘焙；只推main，release按既有规则保持。

## 最高楼层资料整合（2026-11-30）

用户要求根据现有资料确认最高楼层并整合。干净main快进同步后，先复读S5/S6平台正文均为21—25F，再读取资料归档任务本轮带入的G01官方竣工总平（2026-10-28，第1页1:500）：逐栋核对1#、2#、3#、4#均标“砼24”，采用**四幢地上24层，最高24层**。平台21—25保留为差异，不用于新默认。E03图有185/195/240㎡及21F，与本项目资料不符，不采用作层数依据；不改另一任务的原件归档。原件hash和裁图见`validation/building-height-sources.json`及`building-height-1/2/3/4.webp`。

`src/building-profile.json`统一记录逐栋24层、官方来源、平台差异、复核日期、默认18层/3m与历史控件边界；构建器内嵌配置、来源链接和文字。模板初始及运行时透明楼栋总层数26→24，新浏览所在层/总层数均1—24，总层数不低于所在层。已有旧设置在原floor1—60/total1—70范围内只读恢复，超24显示“历史自定义，仅作示意”，不写回；保存/账号同步继续暂停。未修改interior.js中的未渲染初始化种子（首次updateFloor立即按新配置重建），避免无意义改变静态烘焙输入哈希。户型墙门、楼栋轮廓、周边程序化环境、层高假设、太阳方向/曝光与烘焙均保持；无需重烘焙。

本地`validation/building-height.json`通过桌面1280、手机390/320、740横屏及Windows WebKit共5环境：默认18/24、实际控件最高24、首层、总层数随所在层提升、层高端点、整栋/平面/室内及昼夜；4组旧记录（含18/26、60/70、26/26、缺总层数）只读恢复，0次写入。219图、13PBR纹理、建筑快照一致、屋顶0缺口、无JS/Shader错误及外部请求。`building-height-render-quality.json`通过桌面/微信UA/缺HDR与depth扩展回退；`building-height-offline.json`带家具单HTML离线通过；Pages8项装配通过。实际WebGL截图在`work/building-height/captures/`，手机均为模拟。构建41,602,894字节，规范化SHA256 `09005086cbc1f54d6931b10da019544352582df77a3ef90ffe752224f3b60a7e`。仅推main，不推进release。此前“总楼层默认26、范围1—70”由本条覆盖。

功能提交`391e07e`已部署公开main，公开HTML SHA256 `9ac8c7dc6a50428fb183cd23ae592e78eb541f6001eeac3867c0e803456e1bf1`与Pages装配一致。`building-height-public.json`通过同样5环境和4组旧记录，219/PBR/屋顶/建筑快照保持，0写入、无JS/Shader错误及外部请求；真实公开截图在`work/building-height/public/`。`building-height-deployment.json`确认release仍`329dd49`、正式HTML hash `3e0c591f…`，feature历史预览保留。后续证据提交不改应用或烘焙。

## 近期开发日志汇总（2026-11-26）

用户要求把效果提升、功能开发等近期修改整理成 list 写入开发日志。已在 [DEVELOPMENT.md 开发日志](DEVELOPMENT.md#recent-changes)汇总2026-11-24—26的修改，按效果 / 模型、功能 / 交互、开发流程 / 资料 / 发布分类，关联功能提交及效果报告 / 验证记录。汇总截至main `2bb14ab`、release `329dd49`，明确区分历史亮度试验、当前四时段固定曝光、VIS-04待修、VIS-05仅main已修和保存同步暂停；T02–T06保持既有待办状态。README增加直接入口。本轮为文档整理，不修改应用或烘焙，不推进release。

## VIS-05主次卧枕头缝边黑斑修复（2026-11-26）

本轮同步干净main到`d1c85ee`后，用户明确要求修复家装A正午关灯、手机均衡最明显的枕头前沿/角部黑点和锯齿暗线。实际逐项隔离：关闭床品法线纹理仍有黑斑；仅隐藏pillow flange独立几何后，枕面仍留已烘焙的暗影；临时均匀顶点照明去除黑影，但旧细管轮廓仍不连续。旧`seam`把细管中心投到布面再仅外偏半径20%，包含埋入布面的采样；手机又对这层单独减面，稳定暗样本/接头在前沿和角部形成黑点。不是静态照明尚未加载或瞬态反射。

`scripts/rebuild_scene_assets.py`新增`sewn_pillow`，每个枕头一层连续闭合布面，17个高度截面、15个64点周向环及上下单极点，单枕1920三角形；侧面细缝边由连续环表达，不叠加相交管件。设置preserve_surface使手机不再减塌细缝边。两间床的枕头/缝边共减少4个独立实体；保留其他18类模型数据逐项相同，床头/床框/床垫/被褥和所有家具位置不改。桌面每床18188→13228三角形，手机9132→8752。`reference-a-master.blend`和双LOD导出更新。

先用本地导出专用预览仅替换原HTML的模型数据，未改构建器的过期检查；通过`export_static_bake_scene.cjs`重导实际组装场景，再完整执行`bake_static_cycles.py`（约243秒），生成124张固定照明/AO/反射、high149842/mobile112847家具样本。构建器校验新模型/场景/烘焙哈希通过，单HTML41,599,752字节，规范化SHA256 `c4872f39981452d8c39d9cb354658b7768a34b71f6a8dbbdb424a0758eded0bc`。原建筑快照、墙线、门、太阳方向/时刻、219图、曝光及灯具能量保持；无运行时截图修补、抬黑或恢复路径追踪。

`verify-pillow-geometry.cjs`检验8份枕头壳体（4枕×2档）的环/三角形分层、同档轮廓<0.1mm、无独立flange、预算降低和18类资产不变；`verify-rebuild-topology.cjs`850实体312414三角形闭合/绕序/退化/法线均0异常。`verify-static-bake-data.cjs`124图/16位精度/顶点引用与场景快照通过。`capture-pillow-fix.cjs`记录PC、390手机均衡和Windows WebKit，正午关灯/夜晚开灯×两卧室×原房间/近景×间隔2秒重复，共48组前后96张真实WebGL；近景沿用基线同一机位/方向/FOV，曝光分别.92/.86。报告生成器`compose_pillow_fix_report.py`会核对所有相机和灯参数一致，不后期调亮。

`measure-pillow-surface.cjs`用独立深度遮罩选择实际PBR画布可见枕面，并内缩2像素；遮罩不用于产品画面。极暗像素阈值为当前枕面中位亮度35%，不是精确缺陷计数，含真实接触阴影。手机/Windows WebKit主卧1.116%→0.019%，次卧1.005%→0；PC主卧0.064%→0.084%（剩余接触边，不能以该全表面指标宣称每像素下降），PC次卧0.345%→0。结合近景与重复帧检查确认原成串黑点/锯齿暗线消除；不宣称所有织物或任意视角无瑕疵。报告`quality-report/pillow-fix.html`，99资源，验证/原始图都保留。历史审计3不覆盖；VIS-04仍独立待修，真机微信待验收，保存/账号同步继续暂停。

本地`pillow-static-lighting.json`64种固定状态、`pillow-decor.json`门/家具净空/安全观景点/四移动视口、`pillow-render-quality.json`画质与HDR/depth缺失回退、`pillow-storage.json`既有设置只读恢复与无写入/云请求、`surface-offline.json`单HTML离线、Pages8项装配全部通过。`pillow-report.json`验证99资源逐字节hash，1280/390宽各48组图片切换/链接与无横向溢出。正式release保持，仅main开发测试。

功能提交`4b9896c`已部署main；公开HTML规范化SHA256 `6c173020dc023f3d9f151185e03c909ebac77961e8a918225e5b55cce210680c`与Pages装配后本地一致。公开PC/手机均衡/Windows WebKit的48张昼夜/原机位/近景/2秒重复帧通过，独立枕面像素测量逐项与本地一致；99报告资源逐字节、1280/390宽各48组切换和链接通过。证据`pillow-fix-public.json`、`pillow-surface-public.json`、`pillow-report-public.json`与`pillow-deployment.json`，实际公开截图在`work/pillow-fix/public`。本轮未推release；公开校验时release已由其他操作推进至`329dd49`（其HTML hash为此前灯控版`3e0c591f…`），本轮保留该版本，枕头修复仅在main。后续证据提交不改变已验应用/模型/烘焙/截图。

## 第三轮效果审计：仍暂不发布（2026-11-26）

按用户要求再次审计，先同步干净main到`a2cca0e`。完整渲染检查绑定该不可变HTML快照（规范化SHA256 `26dd729cad15724c0f9a1a546898e7e6d4213144fcbd4e54470abb31c1397f41`）；审计期间另一任务提交灯控`84a30f4`，另对其做桌面/手机×5房间×昼夜20对同机位/方向/FOV/灯状态补查，平均RGB绝对差异最大0.0138/255。1440/390/320/740横屏四视口新灯控无重叠或横向溢出。混入不同开发中版本的初次后半段证据留在`work/main-audit3-mixed-20261126/`，不用于报告验收。

VIS-01原过亮在审计机位复核通过：手机卫生间夜晚接近白色49.18%→0%，厨房正午开灯三通道≥250比例10.69%→0%；墙砖/台盆/柜体层次恢复。当前灯具能量基准50%、四时段曝光1/.92/1.04/.86实际生效；卫浴模型亦变化，像素比例不是照度或单参数实验。VIS-02墙顶斑驳与VIS-03陶瓷折面继续通过。仍有两项P2：VIS-04改变书房门使主卧整体退出固定照明并改变明暗；VIS-05主次卧枕头前沿/角部黑点和锯齿暗线，正午关灯时在Chrome/Windows WebKit原页面稳定重复，84a30f4亦可见。本轮未确认新的独立缺陷，未重新证明黑斑根因。

完整快照74张房间/细节图、四环境64照明状态通过；Chrome真实鼠标拖动松开16组753帧无静态/反射/曝光/机位跳变。858实体323094三角形拓扑通过；219贴图、建筑快照、屋顶0缺口、门闭合/扫掠/家具净空与无页面/Shader错误及外部依赖请求通过。手机/微信UA/WebKit均为模拟，非真机验收；保存/账号同步继续暂停。

报告`VISUAL_AUDIT3_2026-11-26.md`；独立图文证据`docs/quality-report/audit3-20261126/`（main公开同名路径）含31张本轮关键图、5张历史对比和39资源清单，1440/390/320布局与图片通过。原始中间文件`work/main-audit3-20261126/`仅本地。保留历史报告；本轮只提交审计报告，不修改应用，不重拍宣传素材，不推进release。

## 主界面灯开关与时段默认灯状态（2026-11-26）

用户要求开灯功能独立放到主界面，切换白天默认关灯、切换夜晚强制开灯。`showLights`原生checkbox由设置移至室内主画面右侧，带“室内灯”和“已开/已关”，不复制控件；桌面右上独立区域、手机与家装按钮同高，横屏避开时间栏。三维/平面不显示室内灯控件，进入室内无需打开设置；设置只保留灯光亮度。

`setDaylight(id,{resetLights=true})`在选择任何时段时设灯状态为`id==='night'`，包括再次点击当前时段；不是每帧强制，之后可以手动开关。切换房间/模式不调用该重置，保持手动选择。恢复旧设置时只有明确boolean `controls.showLights`会跳过时段重置，以只读保留用户既有状态；没有该字段的旧记录使用对应时段新默认。保存功能继续暂停，不新增写入或云请求。

主控件已在sidebar外，`render-quality.js`/`static-lighting.js`的input/change监听显式包含`#showLights`，保证反射和静态照明同步重算。settings-storage启用分支同步识别，暂停分支仍早返回。保留`button[data-time]`精准匹配，未恢复canvas松手误触发。手机诊断固定样片先选时段再显式开灯，避免新默认改变诊断样片；static-lighting/exposure/render-quality检查的设置顺序和主控件位置同步更新。

无几何、材质、灯具能量、四时段曝光、太阳方向/时刻或烘焙修改，无需重烘焙。`verify-main-light-control.cjs`覆盖桌面1280、微信触屏模拟390/320、740×360横屏、Windows WebKit和缺HDR/depth扩展；通过真实时间按钮/checkbox点击和键盘验证时段默认、手动覆盖、再次选择时段重置、跨房间/模式保持、控件无遮挡/无溢出/40px以上触点。另验证旧清晨开灯/夜晚关灯记录只读恢复、之后选择夜晚强制开灯。219图/屋顶/建筑快照与保存暂停保持；64种静态照明（4环境×16组合）回归通过。证据`main-light-control.json`和`main-light-static.json`，截图在`work/main-light-control/captures`，手机仅模拟。

最终构建42,107,618字节，规范化HTML SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`。`main-light-render-quality.json`的桌面/手机/缺扩展画质切换通过；`main-light-mouse.json`的16组实际鼠标松手检查通过；`main-light-exposure.json`四曝光/显式灯强与旧照明回退通过；`main-light-storage.json`旧游客/账号只读恢复、无新增写入/云请求、手机横竖屏及截图通过；`surface-offline.json`带家具单HTML离线通过，Pages8项装配通过。只推main，正式release保持。

功能提交`84a30f4`已部署main；公开HTML SHA256 `9a15da7d5b1f4c090d5a1dacf928f9543af99fec34d6a6f465a48f60449e938e`与Pages装配后的本地内容一致。公开桌面、390/320宽手机模拟、740×360横屏、WebKit、缺HDR/depth扩展的主开关/键盘/时段默认/手动覆盖/跨房间与模式/旧记录恢复检查全部通过，219图/建筑快照/屋顶保持，无脚本或Shader错误、外部资源请求。记录`main-light-control-public.json`与`main-light-deployment.json`，公开截图在`work/main-light-control/public`；手机为模拟。release仍`7b53b23`、正式HTML hash `5057ce9c…`；后续证据提交不改应用和截图。

## 电脑鼠标松开瞬间闪光（2026-11-26）

用户进一步定位到电脑拖动转动视角、鼠标松开一瞬间闪光。同步干净main到`c57fff0`后，用Playwright真实鼠标按下/移动/按住/松开复现：pointerup之后的普通canvas click使静态照明disabled、合成updates增加、反射revision变化，出现短暂旧照明回退后恢复；正午/夜晚、开/关灯均可见。此前直接改相机参数的转向检查没有产生浏览器click，未覆盖此问题。

根因为`body.dataset.time`用于场景状态与CSS，而`render-quality.js`和`static-lighting.js`的全局click事件用`closest('[data-time],…')`匹配祖先，任意普通点击都能匹配body。现在限定为`button[data-time]`；`settings-storage.js`启用分支同类事件也同步限定，暂停分支仍enabled:false、只读恢复、不写入/不联网。没有屏蔽canvas click、阻止正常事件传播或改变鼠标转向逻辑。

四时段曝光1.00/.92/1.04/.86、自然光增益、灯具能量、太阳方向/时刻、建筑/模型与所有烘焙保持。无需重烘焙，只重建单HTML（42,106,041字节，规范化SHA256 `26dd729cad15724c0f9a1a546898e7e6d4213144fcbd4e54470abb31c1397f41`）。

`validation/verify-mouse-release.cjs`用真实鼠标拖动和松开，记录每个最终WebGL帧，按住停止后再松手，逐项检查static/updates/reflection revision/captures/exposure/camera。旧版4种客厅状态均复现，夜晚开灯最大均值跳变56.6094（0–255，非照度）；修复后Chrome桌面精细/轻量、缺HDR/depth扩展、Windows WebKit桌面、触屏微信UA共80组（四时段×开关灯×毛坯/A）3342帧通过。触屏原生touchend会阻止合成click，按pointerup验收；触屏与桌面分批验证，合并时检查每项断言、引擎和源码hash相同。测试只在采集页抑制一次性赞赏弹窗，应用弹窗未改动。

真正的时段按钮、灯开关、门状态回退/恢复均通过；`verify-storage-suspended.cjs`验证PC、390宽手机与WebKit、旧设置只读恢复、无写入/云请求；单HTML离线与8项Pages装配通过。80组每环境219贴图/屋顶/保存暂停保持。证据`mouse-release-before.json`、`mouse-release-after.json`、`mouse-release-storage.json`及`surface-offline.json`；报告`quality-report/mouse-release.html`含同机位/曝光的真实小画布，仅放大排版，不做亮度修补。报告34资源hash和1280/390宽4种状态切换通过。正式release不推进，真机验收仍待完成。

功能提交`10e1b1d`已部署main，公开HTML SHA256 `5164fa35ed648c32b5c0163eb87c888fdc40f074f3c532e1c324fbb4f0de52cf`与Pages装配后的本地内容一致。公开Chrome16组四时段/灯/装修、758帧实际鼠标事件全部通过，无静态回退、缓存版本/合成次数/曝光/机位变化；公开PC、390宽手机旧游客/旧账号与WebKit保存暂停/启动/屋顶/设置隔离通过。公开报告34资源hash、1280/390宽各4组切换通过，见`mouse-release-public.json`、`mouse-release-storage-public.json`、`mouse-release-report-public.json`、`mouse-release-deployment.json`。release仍`7b53b23`、正式HTML hash `5057ce9c…`；后续证据提交不改应用和已验图片。

## 白天天光、四时段固定曝光与关灯瞬态（2026-11-26）

用户要求提高白天特别正午的日光和天光，修复关灯后移动视角短暂高亮，并为各时段按画面分别校准固定曝光；漫游镜头高度扩为1.0–1.8米。用户已撤回太阳位置问题，明确现有早中晚位置正确，不修改太阳方向、时刻、光斑位置或烘焙。保存/账号同步仍暂停（T06）。

`house.template.html`新增仅室内应用的线性分量校准：清晨sun1.18/sky1.30、正午1.35/1.65、黄昏1.10/1.20、夜晚1/1。原日光170%、天光140%滑块与既有只读恢复保留，控件独立作用于对应实时和烘焙分量；Cycles漫反射/反射及原219图回退共享有效增益。灯具基准仍50%，室内曝光改为清晨1.00、正午0.92、黄昏1.04、夜晚0.86，替代此前统一80%的规则；同一时段不随开关灯/房间/视角变化，总览和平面原曝光保持。只读诊断`naturalLightCalibration`及`lightingCalibration.exposurePresets`。

实际逐帧复现高亮原因为：新静态照明生效到新房间反射安装之间，旧状态反射曾被`prepare()`重新启用。`render-quality.js`现在invalidate立即将反射强度归零，注册材质先置零，仅启用与当前revision一致的缓存。保留同状态房间缓存，未恢复路径追踪。修改不涉及几何/材质/烘焙资产，无需重烘焙。

`eyeHeight`范围由1.1–1.8扩为1.0–1.8米，标签明确范围，默认1.5米、步进5厘米；原即时升降、换房间和模式返回仍沿用本次高度。原设置只读恢复继续按新范围限制，新调整仍不保存。

`capture-daylight-strength.cjs`采集本轮修改前40张、增强光源且原曝光40张、最终64张桌面/手机真实画布；同机位/FOV/滑块，不做后期调亮。`capture-exposure-presets.cjs`在7房间×4时段×开关灯比较3档曝光，形成168项记录；报告曝光专项提供其中24张原曝光图和最终图。正午最终关灯PC客厅画布均值94.1→113.2、餐厅58.4→74.5，单位为0–255画面亮度，非照度；所有正午关灯房间三通道≥250像素采样为0，不能据此宣称任何视角均无高光。

`verify-lighting-transitions.cjs`检查桌面、手机模拟、缺HDR/depth扩展、Windows WebKit，夜晚/正午各144帧，共1152帧；关灯、转向、跨客餐厅边界和返回期间无旧revision反射，曝光保持。`verify-daylight-controls.cjs`验证四时段增益、两滑块独立响应、回退使用相同增益、太阳与建筑/烘焙文件hash保持、可见镜头高度键盘端点及跨房间/模式保持。`verify-exposure-calibration.cjs`按四固定值更新；报告生成器为`scripts/compose_daylight_strength_report.py`，入口`docs/quality-report/daylight-strength.html`。

模型和219图保留；后续继续处理既有VIS-05枕边黑斑与真机目视验收，不能将自动化通过等同全场视觉无瑕疵。仅main开发测试，不推进release。

最终构建42,105,946字节，规范化HTML SHA256 `d4a81450946f8a3bee7aa8649a673ce9ea4c202c68f749f56f1181817261cb86`，与最终截图及验证一致。64种固定照明状态、四档画质/HDR/depth回退、旧设置只读恢复和无云请求、单HTML离线、8项Pages装配通过。报告184个资源hash及1280/390宽两套界面，各80种主对比和24种曝光对比通过，无横向溢出。证据`daylight-static-lighting.json`、`daylight-render-quality.json`、`daylight-storage-suspended.json`、`daylight-report.json`与`surface-offline.json`。

功能提交`5f3c374`及报告换行hash修正`87c823b`已部署main；公开HTML规范化SHA256 `17e328adf3044d722fb5a2233a5e4a36febb1e4e2abaca49f2679d2e466fd59b`与Pages标题/设置键转换后的本地内容一致。公开PC/手机独立光源控制、四时段开关灯固定曝光、1.0/1.8米键盘端点和换房间/模式高度保持通过，公网1152帧关灯/转向/跨房间检查也全部通过。报告184个资源逐字节匹配，1280/390宽各80个主对比与24个曝光对比及链接通过。证据`daylight-controls-public.json`、`lighting-transitions-public.json`、`daylight-report-public.json`、`daylight-deployment.json`。正式release仍`7b53b23`、HTML hash `5057ce9c…`，历史feature保留；后续证据提交不改已验应用与画面。

## 修复后独立复审（2026-11-26，第二轮）

用户表示除VIS-04外均已修复，要求再次审计。本轮同步后检查 `1ac446d`：VIS-02墙顶云团暗块、VIS-03陶瓷三角折痕/放射纹在原机位复核通过；VIS-01默认100%灯强的过亮仍可复现，记录显示此前只提供降低灯强/曝光对比，尚未选择/修改默认。手机卫生间夜晚接近白像素49.2%（原49.6%），厨房正午三通道≥250像素10.7%（原10.8%），统计仅为同图像区域比较，不是照度。VIS-04保留为已知未修复。

新增VIS-05：主次卧枕头前沿/角部局部黑斑与锯齿暗线，在正午关灯、静态与房间反射均完成后稳定复现；Chrome/Windows WebKit及间隔2秒重复帧确认，不声称是本次修复引入，根因待排查。74张新房间/细节截图与64种照明状态、219图、建筑快照、屋顶0缺口、门闭合/扫掠/家具净空及660实体拓扑复核通过，无脚本/Shader错误。手机均为模拟。

报告 `VISUAL_REAUDIT_2026-11-26.md`；图文证据 `/preview/main/quality-report/reaudit-20261126/`，临时原始采集 `work/main-reaudit-20261126/`。保留上轮报告作为历史证据。本轮仅提交审计记录和证据，不修改应用、参数、模型、烘焙和宣传素材，不推进release。

## main 显示效果检查，暂不发布（2026-11-26）

用户要求先检查 main 的显示错误与瑕疵，检查通过才重拍宣传素材并正式发布；随后指出室内过亮，并明确“问题先记录不急着修改，有问题也先不发布”。本轮仅记录，应用源码、模型、烘焙、默认参数和宣传素材均未修复或替换，release 不推进。

被检查提交 `10fd147`。重新采集桌面/手机74张房间与细节图、64种照明状态及WebKit验证。记录4项：VIS-01 默认开灯过亮、VIS-02 白天关灯墙顶斑驳、VIS-03 陶瓷盆体/马桶圈折面阴影、VIS-04 门状态改变使其他房间全局光照回退产生观感跳变。明暗统计用于同机位比较，不是照度测量；推测根因尚未确证。功能、219图、几何快照、屋顶0缺口、门闭合/扫掠/家具净空和660份实体拓扑检查通过，不等于视觉通过。

问题与复现见 `VISUAL_AUDIT_2026-11-26.md`，在线证据入口 `/preview/main/quality-report/audit-20261126/`，临时原始采集 `work/main-audit-20261126/`。手机/微信UA及Windows WebKit均为模拟，未进行真机验收。后续仅在用户另行要求时实施修复，不能因检查脚本通过自动推进正式发布。

## 仓库首页改为用户看房引导（2026-11-25）

用户要求首页从访客视角引导操作，保留大部分功能链接，去掉刻板项目/功能介绍及制作细节。`.github/README.md`改为“先在手机里，逛一遍自己的家”，首屏直达正式看房与家装A；按三维→平面→室内给出简短操作，再引导阳台昼夜、毛坯/A、材质/门/楼层与相机保存。保留视频/字幕、六宫格、平面SVG/PDF、房间截图、装修灵感、小区资料、检测和新版预览等入口，保留靠前的自愿赞赏支持。

删除首页功能表格、“关于这个项目”与录制/配音/验证等制作过程文字；维护内容保留在根README和资料文档，不变更图片或视频。预览入口保留明确标签与设置隔离说明，正式看房仍指向release根网址。仅文档变更，不构建应用、不改模型/烘焙、不推进release。

检查保留原有17类链接目的地、14处本地相对路径有效；GitHub GFM渲染在1280×900、390×844及320×740三视口无横向溢出，三张图片全部加载。独立浏览器上下文在正式看房页按文案核对三维放大/重置、平面/室内、阳台/四时段/关灯、装修切换、设置分组和相机预览，均与指引一致。证据`validation/repository-home-guide.json`；本地预览与截图在`work/home-guide/`。模拟操作不作为物理手机验证。

实际远程默认分支经`git ls-remote --symref origin HEAD`及GitHub API核对为`release`，所以仓库根首页仍显示release中的旧首页；main文案提交为`fff0376`。用户明确选择“先保留在main，等正式发布时同步”，本轮不得为更新根首页单独推送release或更改默认分支。查看新文案使用`https://github.com/aimspike/HangZhouPHMT/tree/main`；根README同步注明此区别。

main分支实际GitHub页面的桌面/390移动视口已确认新开头、三步指引、无功能表格及制作细节，3图正常、正文无横向溢出，公开Markdown与本地一致，测试部署SHA为`fff0376`，release仍`7b53b23`。记录`validation/repository-home-guide-public.json`，实际页面截图在`work/home-guide/github-guide-*.png`。

## 入户门框、冰箱、油烟机与窗帘复核（2026-11-25）

主干修正四项用户目视反馈。入户门原始门洞从 z=2.90m 开始，但厨房横墙延续至约 2.98m，门框合页侧被吞入墙中；现在从实际墙体求露明边并留 2mm 装配余量，门套与门扇按可用开口装配，偏置合页避免开门擦墙。原始墙线和门洞未改，`doorClosure()` 仍扫描完整原始开口，入户门将横墙实心返回作为合法封闭面；不是跳过被遮住的采样区。

冰箱 Blender 主文件及双 LOD 改为专用 `applianceIvory` 米白非金属面板，粗糙度 .78、房间反射系数 .16，简化面板并移除夸张饮水口。`shadeDecorMaterial()` 保留材质已指定的反射强度；其他家具继续原值。厨房地柜被 Blender 替换后原 fallback 中的吊柜未执行，本轮新增独立吊柜/防溅板与柜下嵌入式油烟机（滤网、控制条、工作灯），对齐原灶台。

客厅和两卧室采用闭合厚壳波浪褶布帘与轻透纱帘，顶盒/轨道补齐，下摆离地约25–31mm；单独细织物材质保留 shader hooks，避免复用大块烘焙褶皱纹理。PC/手机分别使用64×18及32×10格，双面材质诊断增加三组独立纱帘。`src/bake-source.json`、`baked-lighting.json`、`plan-layout.json` 均保持原值；不重算建筑烘焙。

专项脚本为 `validation/verify-room-refinements.cjs`，检查实际门框/门扇25步与墙的相交、完整门洞覆盖、所有可选门型/家具净空、窗帘闭合网格/离地、材质和保存。前后同机位/同FOV/同时段真实画布对比位于 `docs/quality-report/room-refinements.html`（PC/手机×6处×昼夜共24对）；生成脚本 `scripts/build_room_refinement_report.py`，不依赖离线棚拍。手机均为浏览器模拟，最终目视验收仍待用户确认。

`2b88ec7` 已部署 main。公开应用、PC/手机Chrome、WebKit、设置隔离、单HTML、专项几何/材质/保存和24对报告通过，记录 `validation/room-refinements-public*.json` / `room-refinements-report-public.json`。公开main SHA256 `167f3aad…`；release 和历史feature内容匹配各自Git。后续证据提交不改应用。

## V16.2 合入 main（当前工作方式）

用户要求画质分支合入 main，后续全部在主干开发。当前工作目录为 C:/PHMT，分支 main；feature/render-quality 保留为历史评审快照。合并保留主干阳台连续顶板、顶灯、天花板设置与已验证的219张新烘焙，接入V16.1家具/PBR/接缝修复。冲突按功能组合解决，生成HTML由源码重建；未改变建筑快照或重新烘焙。版本16.2。主干效果报告在 /preview/main/quality-report/，release正式站保持独立发布。


主干合并提交 `50dc9b1` 已推送，[Pages工作流45561896113](https://github.com/aimspike/HangZhouPHMT/actions/runs/45561896113) 成功。公开main与Git匹配，PC/手机Chrome/WebKit、设备检测、单HTML离线、阳台专项和效果报告验证通过。证据见 `validation/rebuild-public.json`、`merge-balcony-public-validation.json`。main页面SHA256为 `ed37ce230e7b2a95d5fdfe0c8c2b64730ea81262486e20c58b304f44f926e661`；后续证据提交保持应用不变。

## 阳台加顶与顶灯（2026-11-25）

在 `main` 为阳台补连续顶板，沿用室内 0.38m 厚度与 2.80m 下表面高度，覆盖阳台至南侧外沿；增加一盏中心暖色吸顶灯，接入现有顶灯开关、亮度及家具局部照明。阳台天花板可单独更换材质，也参与全屋天花板设置。设备平台仍不提供天花板设置。墙线、门洞和家具布置不变。

浏览器 `houseBakeSource()` 导出仍为 133 mesh / roof 130；屋顶形状改变，必须使用本次完整灯光、太阳与天光烘焙。新增 `src/roof_geometry.py` 从导出轮廓统一生成烘焙遮挡与贴图范围，避免阳台顶板只显示而不遮阳。屋顶 atlas 扩为 640×1286；其余贴图数量仍为 219。验证入口为 `validation/verify-balcony.cjs`，结果见 `validation/balcony-*.json`。

本地 Chrome 1280×900、微信 UA / 触屏模拟 390×844 与 740×360：219/219 贴图、包含阳台的屋顶 0 缺口、灯光开关与调光、天花板显示与材质保存、旋转及门 / 家具净空通过。`verify-render-quality.cjs` 的昼夜、画质保存、HDR / depth 缺扩展回退通过，8 项发布隔离测试通过。灯光图 G/B 在天光重算前后逐像素一致。实际画布截图以 WebP 保存，未进行真机微信验证。

功能提交 `79b8016` 已推送 main 并在公开预览完成同组桌面 / 手机模拟回归。公开 HTML 与构建一致，独立 file 单 HTML 启动通过；release 正式 HTML 和 feature 预览保持。公网记录见 `validation/balcony-public-validation.json` 与 `balcony-deployment.json`。

## V16 A 材质 / 模型重建（2026-11-25）

用户确认继续原家装 A 风格。V15 已用 `2377c58` 完整回退并确认公网；随后在同一 feature 分支建立 Blender 5.3 可编辑米制资产、PBR 图与 high/mobile LOD，完成 16 类主要家具及踢脚 / 窗框收口层。`assets/rebuild/reference-a-master.blend` 为源文件，`scripts/rebuild_scene_assets.py` 与 `prepare_rebuild_materials.py` 生成数据，`build_house.py` 校验源脚本哈希后内嵌，当前 HTML 约 10.24MB。

13 张去重 PBR 图全部加载；原始建筑快照 / 门洞 / 219 图不变，画布清晰度与光照恢复原方案，未恢复运行时路径追踪。PC / 手机 LOD、家具 / 门 / 通行 / 保存、HDR / depth 回退、Chromium / Windows WebKit 及报告检查通过，见 `validation/rebuild-*.json`。报告有 PC / 手机各 6 组真实网页前后对比；另有 4 张明确标注的离线 Cycles 独立模型棚拍，不可用后者冒充网页效果。

详细内容和质量边界见 [ASSET_REBUILD.md](ASSET_REBUILD.md)。T01 保持进行中：本轮完成主要资产重建，不宣称整体达到工业级；全屋照明、参考图目视验收和物理手机微信持续性能仍待完成。正式 release 与 main 应用保持原版，feature 仅供评审。

功能提交 `328b8ac` 已部署；公网三入口逐字节对 Git、PC / 手机 Chrome / WebKit、16 模型与 13 PBR / 219 烘焙加载、检测及设置隔离、单 HTML 离线通过，记录 `validation/rebuild-public.json`。本任务未推送 main / release；公网核对时 release 已由其他操作推进到 `7b53b23`，正式应用 HTML 哈希仍是 V14.2 的 `5057ce9c…`。后续验证文档提交不改已测应用。

## 画质回退与重建（2026-11-25，覆盖 V15）

用户目视评审认为 V15 不如优化前，要求先回退，再细致重建材质和模型，目标工业级。已撤销 V15 两个功能 / 报告提交，恢复 `7b53b23` 的应用源码、材质、烘焙纹理与原分辨率；保留独立 feature 预览部署。后续质量必须以参考图、近景模型 / UV / PBR 资源、真实网页效果及手机预算验收，不再以短时模拟帧率代替视觉验收。重建沿用原 A 风格，继续 feature 分支，正式 release 不变。

## 当前分支规则（2026-11-24）

`main` 为开发分支，`release` 为正式发布分支。正式展示根网址始终取 `release/docs`；main 测试链接为 `https://aimspike.github.io/HangZhouPHMT/preview/main/`。修改完成后验证并推送 main、检查测试部署；只有用户要求正式发布时，才将已验证 main 快进合入 release。此规则覆盖下方历史条目中“推送 main 即发布正式版”的流程。

GitHub Actions 同时检出两条分支，由 `scripts/assemble_pages.py` 合并静态站点；根 HTML 不作修改，main 测试 HTML 增加标题标记、noindex 和独立 localStorage 命名空间，避免污染正式版设置。六项发布隔离单元测试位于 `validation/test_pages_assembly.py`。当前实施说明和发布步骤见 `DEPLOYMENT.md#分支与发布流程`。

更新时间：2026-11-24。当前版本 V14.2。先阅读本文件及 REQUIREMENTS.md；完整会话快照位于本地 `.local/`，不在 GitHub 中。历史版本条目保留当时状态；当前变化见文末。

## 模型与环境

- 户型外包络约 6.2 × 12.5m；全部墙体正交。用户的整层参考左端阴影为此户型，整栋不是简单复制本户型。
- 杭州 30.2741N / 120.1551E，UTC+8。阳台方位角190°，图纸上方10°。
- 太阳参考日期2026-11-18；清晨07:09、正午11:45、黄昏16:38、夜晚21:00。NOAA近似方向，详见solar-presets.json。
- 默认18层、3m层高，室内地坪相对地面51m；眼高1.5m，FOV105°。总楼层默认26层为示意，可1–70调整且不低于所在楼层。

## 源码入口

- `src/house.template.html`：建模、UI、主循环、烘焙shader和诊断接口。
- `src/interior.js`：按房间裁切可见墙面、地面和屋顶下表面生成独立材质；7扇门及开关/碰撞；整栋透明结构。
- `src/environment.js`：程序化云、城市、小区以及地面随楼层偏移。
- `src/build_house.py`：将Three r128、OrbitControls、FXAA、Lucide子集、环境代码及219张内嵌PNG纹理写进一个HTML。
- `src/redraw_plan.py`：重建SVG、PDF和PNG；`src/make_solar.py`计算四种天空时间。
- `src/bake-source.json`：当前133个mesh、屋顶id130。`houseBakeSource()`可重新导出原始几何；材质拆分前已捕获快照。
- `src/bake_lighting.py`烘焙73张灯光贴图；`src/bake_sun.py`为3个太阳方向生成RGB贴图，最终`baked-lighting.json`含219张图（73灯光/天光 + 73三时段太阳直射 + 73三时段太阳反射）。

## 关键修复

1. 夜间异常光斑：旧baker的direction是表面指向灯，却对downward用了负y，导致地板与下墙缺少直射，1.15m虚拟点反射光的硬遮挡和半径裁切形成奇怪形状。现改正正y，顶灯使用5个面积采样，反射改为房间内连续平滑场，客餐厅连通；室内模式即使隐藏天花板仍使用烘焙。
2. 房顶厚0.38m，包络跨过墙顶约0.16m，覆盖凹角，顶灯二次反射照亮顶面。射线扫描当前覆盖无缺口。
3. 材质按房间边界裁切墙两侧及屋顶下表面，保留uv2和shader钩子，uv改为世界尺寸重复纹理，group按material合并以控制draw call。隐藏重复floorFill，裁去卧室交叠地板。tiny墙补uv2并使用平滑室内shader。
4. 7扇门：入户、书房、厨房、卫生间、储藏间、主卧、次卧；原阳台玻璃滑门保留。入户默认关，其余默认开约86.4°。门线段为太阳烘焙提供动态遮挡；关门时室内移动有碰撞。
5. 整栋轮廓来自references/whole-building-reference.png，户型在左端，包含中廊及两处凸出公共区。楼栋只在三维显示；所在层金色，其他层透明，当前层留空避免遮挡。整栋按钮fit全栋，重置返回户型；远景隐藏重叠房间标签。
6. 微信适配：visualViewport/WeixinJSBridgeReady重算尺寸、canvas显式设置、面板默认收起，手机限制DPR和帧率，MSAA+FXAA。无WebGL时内嵌SVG降级。contextLost事件前也用gl.isContextLost()保护frame/renderView，避免shader null trim错误。

## 验证

桌面WebGL1启动正常，无JS/shader错误；219/219图完成；roofCoverage()为0缺口；7扇门全关/全开；厨房修改不改变书房；夜间墙面和屋顶平滑，FOV105°、眼高1.5m。手机模拟含320×740、390×844、740×360、568×320，UA包含MicroMessenger，模型覆盖视口，面板正确开关。详见validation/。仅模拟微信UA与屏幕，尚未真机测试。

只读诊断：`houseViewer.diagnostics`、`.roofCoverage()`、`.bakedMaps`、`.finishes`、`.doors`、`.building`。场景数据通过`houseBakeSource()`导出。修改后必须构建，并检查公开部署。

## 迁移与发布

源工作区和旧版V3–V6保留。新项目采用`src`、`plans`、`references`、`context`、`validation`及`docs`布局。GitHub仓库和Pages目标为`aimspike/HangZhouPHMT`，Pages入口`docs/index.html`。实际发布状态记录在`context/DEPLOYMENT.md`。

## V8 门与木纹更新

- 两间卧室平开门的合页分别放在中间隔墙两侧，向各自卧室开90°；合页侧门框加宽，预留把手和门挡空间。
- 入户门采用深木色面板、古铜细条、双面智能锁与竖把手。
- 其余6扇房门支持平开／双扇推拉，推拉采用洞口内双轨叠合，开启净宽约半个门洞；每扇门可独立透明，也可全部透明，透明仅改变显示，保留碰撞和太阳遮挡。
- 门洞按真实墙面内沿对齐；门扇与框重叠22mm，加门槛和顶框。平开与推拉闭合时，每扇1426条覆盖射线均无缺口。门遮挡数组扩大到16段。
- 木纹改为同一灰度值控制RGB，去除彩色噪声，降低色差、拼缝和凹凸；墙面竖向木纹，地板横向木纹，默认色改成低饱和浅橡木。
- 用户明确要求：每次修改完成、验证后提交并推送GitHub，更新Pages。已写入AGENTS.md。
- Codex app-server已创建项目并将本会话projectId关联到它；当前桌面侧栏未成功登记，本轮运行目录仍为原工作区；需在应用“添加项目”选择独立目录。新项目完整文件在独立目录，下一次在新目录继续可直接读取上下文。

## V9 门型与安装位置（覆盖V8选择规则）

用户确认：两间卧室不能推拉，只能贴墙开合。master/second不再显示门型下拉框，维持原门洞。entry仍平开。study/kitchen/bath/storage默认sliding，可切回平开；推拉双扇向同一侧移出洞口叠合，安装在房间外墙面，书房向左、厨房向右、卫生间向左、储藏间向右。外侧双轨避开门框，把手采用薄型内嵌造型。

诊断houseViewer.doorMotion()对每扇推拉门25步、其他门型及开合5625种状态进行包络检查；墙体、门框与其他门无相交，四扇均在房间外。另检查完整移动扫掠包围盒，也无相交。houseViewer.doorClosure()每扇1426条射线，默认门型均无缺口。记录见validation/v9-motion-validation.json。

## D盘迁移

项目现位于 `D:/HangZhouPHMT`，原位置为 `C:/Users/Admin/Documents/Codex/hangzhou-89a-house-viewer`。全部源码、图纸、Git历史及完整本地会话备份已迁移；早期工作区work/outputs归档在 `.local/legacy-workspace/`。183个项目文件及1086个历史文件复制后逐一SHA256核对一致，再在D盘重新构建和验证。

后续命令与编辑明确使用D盘项目，切勿继续改历史C盘目录。桌面本轮cwd不会自动切换；后续从D盘目录打开项目。

## V10 日光与天光

用户要求增强白天阳光入室，并计入天空亮度对室内的辐射。早中晚继续按杭州/朝向计算07:09、11:45、16:38三组太阳方向。

- `daylight_transport.py`共享117个含细窗框的遮挡体、完整屋顶、射线可见性和房间体积插值。
- `solar_bake.py`：每texel采样太阳盘5个方向；按照到墙地面的能量计算40个重要性采样的漫反射面元，生成每房间的方向辐照度体积，再三线性插值到贴图。太阳直射与反射各RGB三时段独立存储。
- `sky_bake.py`：64个上半球方向按天顶亮度加权采样，计算窗口可见天空的漫射，并用48个面元样本计算反射。天光体积只在单房间内平滑，避免稀疏采样斑块，不跨墙滤波。客餐厅视为连通房间。
- 灯图R重用为天光+反射，G/B灯具数据逐字节保持；新加太阳反射图，总计219张内嵌PNG。天光和太阳反射使用sqrt辐照度编码，弱光精度提高，shader解码；天光加微量抖动减少色阶。
- UI分别调整室内日照强度（默认170%）和天光强度（默认140%）。室内白天曝光校准为preset×1.42，夜间仍×1.08。夜间太阳权重全零；灯具G/B校验完全一致。
- 219/219加载、屋顶直接太阳max0且反射和天光为正；手机360×780、390×844、740×360模拟无溢出/脚本错误；天光低/高实际像素亮度有明显变化。截图含关闭顶灯的自然采光以及夜间回归。
- 运行`python src/bake_sun.py`全量重烘焙；`--bounce-only`重算太阳反射与天光但保留已有直射贴图。几何改变必须全量。`bake_lighting.py`之后始终再运行`bake_sun.py`，再构建。
- 漫反射为静态近似，按默认门洞和固定中性色反射率烘焙；动态门提供太阳直射遮挡，不能实时重烘焙间接光。周边建筑为示意，不用于太阳遮挡计算。

## V11 图纸复核、承重标记和门框

- `src/plan-layout.json` 统一25条墙线、13个洞口、7扇门和23段照片实黑区域。`redraw_plan.py` 与模板均从此读取，不再分别维护门洞。详细对照见 `context/PLAN_AUDIT.md`。
- 储藏间门洞根据照片从偏下位置改为约 z=6.50–7.30 m，门、框和门楣同步移动；其他门位置保持，卧室仍只贴墙平开。厨房和阳台门洞不再被矢量图的连续墙盖住。
- `createBearingMarkers` 为独立显示层，按实际墙体裁切并跟随剖切高度；三维墙帽带、平面红色墙段，室内隐藏，不进入烘焙或碰撞，也不覆盖房间材质。
- 平开框与推拉框分组切换；推拉为薄包边、双轨罩壳/端盖、齐平收口，取消平开门挡及高门槛。平面另有门符号，随门型/开关更新。
- 门验证会检查完整可见祖先链与当前门框。新增 `houseViewer.bearing` 与 `.planLayout`。标记颜色不随曝光洗白；平面视域避开顶部控件。
- 阳台右侧实黑短墙端独立于低矮围护，按原图保留墙端。烘焙快照123个mesh，屋顶id120。按新几何重算灯光与早中晚太阳/天光；储藏间门洞旁短墙段采用平滑填光。
- 用户补充推拉门为吊轨式；上方每叶两个吊轮，轨罩内承重，无地轨和门槛。平开框用户确认“既要窄，又要包住整个门洞”：可见包边40 mm，内衬32 mm覆盖墙厚。卧室偏置隐藏轴保持旧轴位，门扇搭接22 mm。
- 手机平面视图竖屏为顶部按钮和底部图例留空，横屏将户型移到右侧并扩大，避免遮挡。标记和门符号采用线性化颜色，保证与图例一致。
- `createPlanGlazing` 在平面模式补充7处窗线和阳台玻璃门符号，覆盖低窗台的剖切面；不参与烘焙。吊轨下有离散小型防摆导向件，没有通长地轨；门体测试包含它们，均无相交。
- V11最终检查：25条墙、13个洞口、7扇门、23段实黑标记/24个显示片段；123个烘焙mesh、219张图；源几何与网页导出完全一致，屋顶0缺口。默认和全平开闭合均0缺口，4扇推拉无碰撞。桌面WebGL1及360×780/390×844/740×360模拟通过。


## V12 直角、全屋材质、保存与路径追踪

- `wall_junctions.py`从正交墙端生成11个缺失外角补片，避免L接头外侧凹槽，低围墙剖切不重新打开全高补角。网页和SVG/PDF共享补角数据。门洞和中心线未改；全量灯光、太阳及天光烘焙已完成。当前`bake-source.json`为134 mesh、roof id131，219张图。网页导出与源完全一致。
- `interior.js`全屋范围按surface分别更新，室外天花板排除。支持合法材质/颜色及门设置restore；保留uv2和shader。
- `settings-storage.js`：游客和每账号分别缓存、150ms本地保存、900ms云同步防抖、JSON导入导出；Supabase REST邮箱OTP/refresh/个人设置RPC，revision冲突需选版本，offline/online/focus重试。HTML默认公开云配置为空，无额外云请求；`cloud/README.md`与`supabase.sql`为部署入口。严禁加入service_role。客户端模拟测试通过；真实云权限和邮箱未测。
- `path-tracer.js`提取当前可见场景（含InstancedMesh矩阵）、CPU Worker三角BVH、路径追踪管理和动态重算；`path-tracer-gpu.js`为WebGL2 GLSL路径追踪，浮点ping-pong累积、每个BVH叶至多6个三角形、面积灯/有限太阳/天光NEE与多次反弹、法线深度引导降噪。独立WebGL2 canvas拷贝到2D overlay，保留主渲染器WebGL1。单HTML内嵌，无额外库。不是RTX扩展。
- 默认实时启动；桌面quality默认high（GPU800宽/256spp/6bounce），mobile默认preview（240宽/64spp/4bounce），手机high420宽；CPU降分辨率128–240宽/32或128spp。质量与降噪保存，模式不保存。350ms停止移动后重新采样，主相机及投影签名自动检测，门/材质/显示/云恢复invalidate；旧Worker消息按serial拒绝。隐藏页面取消累积。截图选择当前路径追踪canvas。
- 近似限制：透明为概率透射，无真实折射/焦散，金属和粗糙度简化；降噪会平滑细纹。天空和城市示意，不用测绘精度描述。CPU缺少GPU降噪且速度较慢。
- 验证：219/219图、roof0 gaps、7门各1426闭合射线无缺口、4推拉路径/扫掠无碰撞，几何导出一致；全屋/分房间隔离、刷新恢复、离线/双设备模拟冲突/账号隔离/密钥拒绝/令牌刷新/JSON不含凭据通过。GPU精细800×600约20.6秒；CPU移动预览首采样约4.9秒；这些为本机，不代表手机真机。
- 手机360×780、390×844、740×360模拟：无溢出、模式可切、面板默认关闭；旋转后必须等待resize更新后检查。仍没有真机微信结果。截图和JSON见`validation/v12-*`。


## V12.1 移除路径追踪（覆盖V12相关条目）

用户反馈路径追踪效果完全不符合预期，已撤除路径追踪入口、质量/降噪UI、frame调用、截图分支、保存键与两个路径追踪源文件及构建内嵌。继续使用原实时烘焙照明，219张贴图、134mesh、屋顶id131和几何完全未变。墙角补齐、全屋材质、本地保存与Supabase接入准备保留，旧settings schema1中的多余渲染键可安全忽略。替代方案和实现瓶颈见`LIGHTING_OPTIONS.md`；本轮不实施新光照方案。


## 2026-11-19 项目及仓库重命名

正式目录为`D:/HangZhouPHMT`，GitHub为`https://github.com/aimspike/HangZhouPHMT`，展示页为`https://aimspike.github.io/HangZhouPHMT/`。由原D盘目录原地重命名，2532个文件、334906255字节逐一SHA256核对一致，含`.local/`会话备份和旧工作区。Git历史与远程GitHub仓库ID均保持；origin已更新为新clone URL。Codex后端项目名称和root已更新，项目ID不变。旧迁移记录及历史验证中的旧URL/路径是当时的事实，后续操作使用新路径。发布辅助脚本现为本地`work/github_publish.py`。网页功能未修改，路径追踪仍处于撤除状态。

## 2026-11-19 公开首页与小区资料

README改为“杭州·璞荟铭庭”，包括在线体验、项目介绍、平面图预览与赞赏支持；原首页工程细节迁入`context/DEVELOPMENT.md`，相对链接随之调整。`references/phmt/`存放概况、历史节点、六个已读来源的摘记和JSON索引。

来源含杭州市民政局地名公告、国立公证处摇号公告、住在杭州网两页、房天下和杭州购房通。重点核对368套、65/89㎡、开发建设单位；平台楼栋层数和指标标明证据性质。地名公告“所在政区”原文为拱墅区，与配售项目资料指向滨江区不符；道路边界、建筑面积和预售证照日期亦存在来源差异，资料页明确保留冲突，首页不采用有冲突的面积或证照日期。当前销售、学区和交付状态未作为事实断言。

`assets/wechat-appreciation.png`为581×581处理图，只保留白底赞赏码，移除黑边、姓名与口号，中央头像局部Gaussian模糊；编码图案保留原像素。仅处理图公开，原图和研究缓存均未提交。已视觉检查；未宣称通过微信扫码实测。

用户追加要求在展示页加入GitHub项目链接。主模板页脚增加`#githubProject`标准外链，在新窗口打开项目仓库，手机与矮屏隐藏原状态文案为按钮留空间，保留42px触控高度、焦点样式和安全区。已重新构建生成HTML；只增加导航，无几何、材质或光照变更，不需重烘焙。

用户再追加一分钟后赞赏弹窗：`src/appreciation.js`计累计前台可见60000ms，同一页面仅一次；后台暂停，在设置面板、截图或操作中延后，避免打断输入。弹窗含面向邻居的支持文案、Star链接与已模糊赞赏码；可点关闭、继续看房、遮罩或Escape退出，Tab留在弹窗并返回原焦点；打开时清空移动，弹窗期间不响应漫游按键。构建把PNG以data URL及模块脚本内嵌，保持单HTML离线，无自动外部请求。横屏页脚给移动按键和承重图例留出位置。扫码仍未用微信实测。

本轮验证：GitHub GFM渲染四份Markdown及本地链接；赞赏码头像外编码像素与裁剪原图完全相同、无EXIF；桌面与320/360/390竖屏、740/568横屏共六尺寸三模式，219/219贴图、外链真实弹出、无自动外部请求和脚本错误。虚拟时钟检查一分钟边界、设置延后、关闭不再提示、焦点循环及Escape不影响漫游模式；另模拟visibility事件检查后台暂停和恢复，320×568弹窗可滚动关闭。记录与截图为`validation/public-home-*`，均属Chromium模拟，不表示微信真机或扫码验证。

用户随后要求README最上方突出赞赏支持与3D在线体验。当前顺序为主标题→3D在线体验链接与简短功能→赞赏支持/赞赏码→项目介绍→小区概况及其余内容。此调整仅移动README内容，展示网页功能未变。

## V13 家装预设 A

用户提供 `C:/Users/Admin/Downloads/1/` 的 9 张装修参考效果图，确认采用“现有 3D 网页增加可切换装修方案，并保存效果截图”。本轮不调用 AI 生成图片。

- `references/interior/preset-a/`：9 张 JPG 按空间与视角改名，原文件内容 SHA256 一致；分类为客餐厅 5、厨房 1、卧室 2、卫浴干区 1。manifest 含原名、尺寸、校验值和判断依据；两间卧室暂按阳台关系对应次卧/主卧，干区位置待核实。
- `src/decor-preset-a.js`：可选家具层，首次启用才构造，181 个部件合并为 78 个 mesh。暖木/米白/深蓝、橙色餐灯、芥末床头；含客餐厅、L 形橱柜、床/衣柜、卫浴、洗烘、书房与储藏家具。壁画、电视画面、顶面灯带只在室内显示；俯瞰/平面隐藏高位装饰。保持原墙线、门洞和两卧室平开规则。
- 新增家具不进入建筑 `bakeMeshes`，`houseBakeSource()` 与既有 134 mesh 快照逐项一致，保留 219 张烘焙贴图。家具使用对应房间灯位的近似填光与地面接触阴影，不声称已重新烘焙家具 GI 或真实镜面反射。
- UI 有“家装预设 A”快捷按钮、设置中的方案切换、分房间安全观景位置、9 张内嵌 WebP 参考图相册及当前效果图保存。相册支持键盘切图、焦点循环、Escape 关闭并保持当前漫游模式；赞赏提示在相册打开时延后。
- 设置 schema1 增加 `decor`，保留切换前方案与 A 的独立材质。切换不丢自定义材质；本地刷新与 JSON 导入导出通过，旧 JSON 缺省原有方案。云配置仍为空，配置后沿既有 payload 同步；未测试真实云。
- `?decor=a` 可直接启用方案；普通网址使用已有设置。截图通过 `captureImage()` 同步重绘再读取 WebGL 画布，避免缓冲已清空时得到黑图。手机/微信使用可长按保存的预览。
- `assets/interior/preset-a/`：8 张实际 WebGL PNG（日间 6 房间、夜间客厅、全屋）及总览 WebP；captures.json 记录相机、FOV85°、眼高1.5m、时段。网页默认 FOV105° 不变。
- 验证：原图字节保持；家具与全高墙不相交；7 门各 25 步、全部可选门型与家具无碰撞；两卧室仅平开，次卧床与床头柜已避开扫掠范围。门闭合 0 缺口、推拉原测试通过、屋顶 0 缺口。桌面 WebGL1、320×740/390×844/740×360/568×320 微信 UA 模拟与旋转，219/219 图、三模式、快捷按钮、相册和截图正常，无自动外部请求或 JS/Shader 错误。真机微信仍未验证。
- 记录：`validation/decor-a-validation.json`、`verify-decor-preset.cjs` 和移动端截图。发布仍为 `main:/docs`，最终 HTML 约 3.48 MB，全部图与模块内嵌。
- 功能提交 `07396d9` 已发布，公开 HTML 与本地规范化 SHA256 一致。390×844 微信 UA 模拟和磁盘单 HTML 均启动正常；公开方案切换、相册、截图预览通过。公网证据为 `validation/decor-a-public.json` 与 `decor-a-public-mobile.png`。详细发布记录见 `DEPLOYMENT.md`。

## V13.1 布局修正、家具细节与毛坯方案

- 用户确认阳台西侧为邻居一体实墙：`platform-divider` 改为0.17m厚、2.96m高且不带guard；矢量图移除该段玻璃线。室内全高，三维跟随普通墙剖切（默认1.1m），不会被阳台围栏额外压低到0.38m。未新增未经确认的承重属性。
- 建筑几何变化后重新导出并全量烘焙灯光、太阳与天光：133 mesh、roof130，73×3共219张图。网页几何导出逐项一致、屋顶0缺口。
- 客厅按参考图与厨房/书房入口、西侧大窗核对：电视在北侧、沙发在南侧。电视柜位于x2.44/z3.43，宽1.45m，前移避开书房外挂推拉停车空间；新增livingTV观景位置与第9张截图。
- 主卧床头按后续用户要求朝西、贴西墙内沿x0.09，次卧床头贴东墙内沿x6.11；两衣柜分别贴bath-south和storage-south北侧墙内沿。由实际模型包围盒测量贴墙误差小于0.001m；主卧床三侧净距约1.005/0.533/0.717m，次卧约0.885/0.734/0.575m（足端/北侧衣柜前/南侧）。这是模型排布净距，不是施工尺寸。
- 家具390个部件合并为108 mesh，31个独立碰撞检查条目、23个漫游阻挡对象。新增软枕/床品褶皱与包边、柜门缝/把手、管状椅架、厨卫五金/植物/书本与洗烘面板。512px灰度木纹/织物/石材凹凸、材质粗糙度与自包含程序化反射环境改善表面；反射环境按昼夜和开灯降低强度，不反射真实房间，不是完整GI或路径追踪。
- 删除旧原有方案家具构造，默认bare毛坯：无家具、墙顶地水泥基底。showFurniture在bare强制关闭/禁用，A仍可独立隐藏家具。schema1的decor为preset/bareFinishes/aFinishes，两套自定义材质分别保存；旧original或缺少decor的设置迁移为无家具水泥毛坯，不重新载入旧装饰材质。
- `validation/verify-decor-preset.cjs` 与 `decor-a-validation.json`：7门全部可选门型25步家具间距无碰撞，闭合无缺口，4扇推拉原扫掠测试通过；床/衣柜贴墙及三侧净距、9个观景位置、全高墙间距检查通过。bare默认/旧JSON迁移、A/bare材质保存刷新与导入导出、9图相册焦点/键盘、桌面下载及移动长按预览通过。
- 320×740、390×844、740×360、568×320微信UA模拟及旋转均通过，设置默认关闭、画布满视口、三模式无溢出；219/219贴图、无JS/Shader错误或自动外部请求。仍未真机微信测试。
- 已更新SVG/PDF/PNG及9张实际场景导出、captures.json与preview.webp。9张用户JPG字节及SHA256仍与原文件一致。最终HTML约3.48MB，WebGL1、自包含、云配置仍为空。

用户随后要求默认夜晚、所有门默认平开，覆盖前述默认推拉：初始daylight为night，7扇可设置的入户/房间门均hinged；四扇仍可手动切换推拉。`plan-layout.json.defaultDoorType`为图纸与网页默认门型共同入口，平面图门符号同步。阳台原建筑玻璃滑门保持原图构造。个人已保存的时间/门型继续恢复。此默认值变更不改建筑烘焙几何，不需要再次烘焙；浏览器仍逐项核对快照。

功能提交 `3aaa4cb` 与默认值提交 `ae4d030` 已推送，Pages成功构建后公开HTML与本地规范化SHA256一致。390×844微信UA公网检查：V13.1/night/7门hinged/219图、设置收起、无溢出/错误/额外资源请求；切换/相册/截图通过。磁盘单HTML与公开SVG/PDF亦通过。证据在 `validation/decor-a-public.json` 和发布文档中。本地完整检查还验证个人选择dusk/sliding可刷新恢复。后续仍需真机微信核验。

### 后续：主卧床头朝西与阳台东墙

主卧床中心改为x1.10/z10.20、旋转+π/2，床头朝西贴x0.09墙内沿，床尾向东；床头柜/台灯/书本改到x0.43/z11.31，挂画移到西墙，地毯和master观景点同步。次卧布局保持。`decor.placements`由实际包围盒记录headDirection及贴墙间距；检查脚本明确断言master为west，三侧通行与门扫掠继续核对。

阳台东侧 `balcony-east` 用户确认也是全高实墙，厚0.18m、高2.96m且不带guard，与原 `balcony-east-post` 接齐。西侧0.17m邻居墙保持全高，南侧仍为原阳台围护；不自动添加承重标记。图纸同步，几何重新导出并全量重烘焙。诊断 `houseViewer.balconyWalls`返回东西侧3段，分别在三维/平面/室内验证普通剖切与全高。当前几何仍133mesh/roof130/219图。

截图额外核对 `validation/balcony-east-solid-day.png`，展示阳台东侧与洗烘柜上方的实墙；主卧朝西实际图更新到 `assets/interior/preset-a/04-master-day.png`。

用户再要求装修方案去掉参考图、保存效果图、进入各种视角：已移除相应按钮/选择框、相册DOM/CSS/事件与构建的9张内嵌预览，面板仅切换和说明。仓库9张原图与预览保留，通用相机按钮和原有房间选择保留；内部安全相机仍供房间移动与自动截图使用，诊断入口改名`captureView`，没有新的界面入口。清除键盘/赞赏isBusy中的相册引用，防止空节点错误。单HTML约3.01MB。测试改为检查已删控件缺省、精简手机设置面板、通用截图及赞赏计时回归。

移除相册后的赞赏回归（虚拟时钟和visibility事件模拟）：后台两分钟暂停计时、恢复前台按剩余时长弹出、320×568可滚动/关闭均通过，无空节点错误。记录更新到`validation/public-home-prompt-edges.json`。

最新功能提交 `96e21b9` 已推送且Pages成功构建。公开HTML/SVG/PDF与本地一致，390×844微信UA再次检查主卧west、东西实墙、装修控件移除、A/bare及通用截图、默认night/7门hinged/219图通过；磁盘单HTML正常，无额外请求或JS/Shader错误。最新证据见`validation/decor-a-public.json`与`DEPLOYMENT.md`。

## V14 渲染与储物间（2026-11-19）

本轮实现覆盖之前“替代渲染仅调研”的状态。建筑仍133 mesh、roof130、219图；`houseBakeSource()`需与源JSON相等，家具与渲染没有修改墙/门或建筑烘焙。

`render-quality.js`为实时增强：WebGL1 depth texture的20样本/12样本屏幕接触遮蔽，按深度双边滤波、与FXAA合成；分房间64/128px六面场景采样，经Three r128 PMREM预滤波，按房间边界盒修正反射方向。只在停下交互/修改场景后更新当前房间缓存，不逐帧重拍。各房间按访问渐进缓存；没有探针的房间先保留原材质。反射只补高光，避免与既有烘焙漫反射叠加。半浮点可用时线性HDR；缺扩展用线性RGBA8，不在RGBE目标做透明混合。天空420m，反射相机far1000m；清背景并恢复渲染状态，防止RGBE指数污染导致黑/白材质。

墙/顶/地与门输入色显式sRGB转线性，数据凹凸/粗糙度使用linear纹理，保留uv2与shader hooks。家具恢复带阴影太阳的直接光，室内无阴影fill关掉，屋顶隐藏时仍有仅投影代理。软包圆角提高分段并平滑法线。窗外住宅按约54–69m示意高度，立面22层窗、阳台/窗框/空调与夜间零散亮窗；云层和雾优化，周边仍非测绘数据。

设置→渲染品质：自动/精细/均衡/轻量；桌面自动精细、触屏/微信自动均衡。保留JSON schema1并新增renderQuality控制项；旧配置兼容。缺depth扩展只停AO，缺half-float则反射LDR；轻量关闭增强。context restore使反射失效重拍。未恢复路径追踪，未加入外部资源。

阳台洗烘柜实际背面贴东内沿x6.11，宽深各0.68m、中心x5.77/z11.95，绕Y+π/2，前法向[-1,0,0]朝西；两台独立洗烘机含金属门圈、玻璃、显示/旋钮与脚垫。

储物间三墙U形架：北架x5.37–6.11/z6.4425–6.6725；东架x5.85–6.11/z6.6725–7.3275；南架x4.65–6.11/z7.3275–7.5575。高2.46m、18mm层板、24mm柱，六层中心高0.22/0.66/1.10/1.54/1.98/2.42m。348个架体零件，含支撑梁、调节孔/螺栓、脚垫、连接片和贴墙固定件。北侧缩短避开门；中央净宽约0.655m，3个独立凸包不封住中央通道。A合计766部件、109合并mesh、33检查条目。诊断placements的轴索引与图纸坐标不同，需要将包围盒z轴2转换成wallFace轴1；gap必须finite再判断，不能让NaN序列化null误通过。

验证：`validation/verify-decor-preset.cjs`为家具/门/屋顶/源快照/材质保存与4种手机视口回归；`verify-render-quality.cjs`为4时段、画质与刷新、房门反射更新、桌面/微信UA/缺扩展降级。运行时间超过1分钟时，测试通过正常关闭赞赏弹窗继续操作。新细节图在validation/v14-*；9张原图保持SHA和字节不变。仍须真机微信核验，屏幕AO只覆盖画面内接触关系，房间反射是缓存的近似，不是真实平面镜，也没有完整家具GI/实时全局路径求解。

V14功能提交 `b4f9d2d` 已发布，公网HTML规范化SHA256 `8d8962d6c0e6938c7f443e6d304db5fd407f7ca14494b664eeeae79e1195b876` 与本地一致；390微信UA、磁盘离线和公开图纸通过。最新结果见`validation/decor-a-public.json`与`v14-render-quality.json`。

## V14.1 手机阴影条纹（2026-11-23）

用户提供 iPhone 微信截图，墙面和天花板出现重复斜向阴影。在 Chromium 手机尺寸下复现 AO 条纹，关闭 AO 后消失。`render-quality.js` 原算法只比较视空间 z，倾斜平面的相邻深度会被误作遮挡；低精度深度与单像素法线放大问题。现在增加接收平面的半球判定、按距离和保守16位深度步长计算偏置，法线基线扩大到3像素，并跳过相机后方采样。保留接触阴影、房间反射、画质设置和全部烘焙数据。

`verify-contact-occlusion.cjs` 以真实 WebGL1 渲染18组平面（16位/默认深度，1.5/4/8m，三种倾角）及两组凸块接触阴影；旧代码平面测试失败，新代码平面无误暗像素且接触阴影保留。`verify-render-quality.cjs` 桌面/微信UA/缺扩展、昼夜、画质保存、反射更新通过，结果另存 `mobile-shadow-render-quality.json`，V14历史证据保留。`verify-mobile-shadows.cjs` 核对毛坯、219贴图、屋顶、几何快照、横竖屏、三模式、屋顶开关与移动。新图为 `mobile-shadow-*.png`。这是 Chromium 模拟，仍未进行真机 iPhone/微信验证。

当前执行环境只挂载 `C:/PHMT`，没有 `D:/HangZhouPHMT`，本次在现有干净 Git 仓库修复；origin与main均核对为正式GitHub项目。未迁移目录、未修改建筑或重新烘焙。

功能提交 `c6efa6d` 已发布，公开HTML规范化SHA256 `82b54b659f05575a216c77a4bbc86ee604a895767b55452d2f34867359dce56f` 与本地一致。公网及磁盘单HTML的390×844 iPhone/微信UA模拟：V14.1、219图、night默认、7门平开、面板收起、屋顶0缺口、正午AO与反射均通过，无额外请求或JS/Shader错误；见 `validation/mobile-shadow-public.json`。GitHub构建API遇到公开速率限制，使用实际发布内容与浏览器结果确认部署。

## V14.2 低精度采样与手机内检测（2026-11-24）

用户反馈手机尤其微信仍有条纹。按新指引执行同步Skill，唯一未提交的AGENTS.md在用户明确选择后独立提交 `01c8e79`，再`git pull --ff-only`成功，随后才修改源码。

V14.1的16位深度缓冲测试未覆盖纹理读取精度。`verify-depth-sampling.cjs`将深度采样值量化到10位小数，在V14.1复现整片墙顶条纹；对天花板固定区域比较正常/量化图，平均像素差约25/255，受影响比例100%。V14.2同样限制时该区域差为0。此为可重现的故障模型，未据此断言用户实际GPU内部精度。

`render-quality.js`显式使用highp深度sampler；手机/触屏/微信在所有画质档均使用兼容烘焙阴影，不创建AO深度附件，也不向FXAA注入深度合成shader。保留材质、家具接触贴片、房间反射；用户的quality选择仍保存。桌面仅具备highp和depth扩展时启用AO。diagnostics新增aoPolicy/screenAOAllowed/depthTextureAttached/shaderPrecision。建筑133mesh/roof130、219图、uv2及几何快照保持，未重烘焙。

新增 `mobile-check.js`，仅`?verify=mobile`显示本机检测面板，四项为毛坯/A的正午/夜晚。自动检查帧、贴图、画布输出和反射错误，人工逐项记录有无条纹；未经人工点击保持`awaiting-visual-check`。报告只在页面内存生成、可复制/下载，无自动上报和账号内容。`settings-storage.js`增加preview模式：检测不写localStorage、不配置云账号、不发云请求，退出后恢复原设置；检测时不启动赞赏提示。正常浏览的存储行为不变。

验证：`v142-depth-sampling.json`记录旧版复现与新版消除；`v142-mobile-compatibility.json`含Chromium Android Chrome/微信UA、桌面，及Windows WebKit Safari/微信UA，已存high刷新、横竖屏与三模式、4项检测、localStorage逐字节一致；自动测试不填写人工视觉结论。`v142-render-quality.json`为4时段、画质保存、反射更新、HDR/depth扩展缺失降级。桌面20组平面/凸块AO检查通过；建筑快照一致、屋顶0缺口，219图。手机检测流程详见`MOBILE_VERIFICATION.md`，README提供入口。

实机状态：未发现可用USB调试手机或云真机配置；访问电脑微信窗口时应用授权超时，没有完成电脑微信UI验证。Windows WebKit和手机UA仍不是实际iPhone或手机微信，须实际手机打开检测链接返回报告及目视结论后才可补记真机通过。

功能提交 `18ddb4f` 已发布，公开HTML规范化SHA256 `5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9` 与本地一致。公开检测入口在Chromium及Windows WebKit手机微信UA下四项自动检查通过、几何一致、屋顶0缺口、无额外请求/错误；见`validation/v142-public.json`。人工字段保持未确认，已请用户在微信及系统浏览器分别返回本机报告。

## 手机功能宣传素材（2026-11-24）

用户要求20秒手机版主要功能视频和六宫格功能介绍图。`assets/promo/mobile-v14.2/`保存最终MP4、1800×2400六宫格PNG、封面与media-info；网页发布副本在`docs/promo/`，直接访问，不增加主应用启动请求。视频为1080×1920/30fps/H.264/yuv420p、600帧、20.00秒、无声中文功能字幕，六段依次三维总览、平面户型、室内漫游、昼夜采光、毛坯/A、材质/门/楼层设置。海报2列×3行，真实页面截图，含入口二维码。

录制为Chromium手机视口及微信UA的实际UI操作，非物理手机；以独立上下文保护个人设置。外框与字幕后期排版，原始录屏与制作脚本在work/mobile-promo及work/*mobile-promo*。无AI重绘或源码、建筑、烘焙变动；六宫格及视频完整解码/播放检查通过。详情见素材README。

### 宣传素材第二版

按用户要求在9.5–19.5秒插入10秒毛坯无家具室内漫游，总时长30.00秒，1080×1920/30fps/900帧；原功能片段保留。新文件`mobile-feature-tour-30s.mp4`、`mobile-video-cover-30s.jpg`、`media-info-30s.json`，记录为`revision-2-validation.json`。漫游采样确认bare/0家具/通行无碰撞/219图，包含实际前进与转向。六宫格第四格改为同一阳台朝窗外的正午/夜晚分屏，全部关闭室内灯，文案为“关闭室内灯，面向窗外看昼夜”，输出`app-features-six-grid-v2.png`。旧素材保留，新成品复制至docs/promo。素材源码和原始录屏在work/mobile-promo-r2及work/*promo-revision*；应用与烘焙未变。

素材提交`5081e74`已发布。公开30秒MP4与新版PNG均返回200，类型分别video/mp4和image/png，逐字节与本地一致；见`assets/promo/mobile-v14.2/revision-2-public.json`。MP4约6.0MB，验证900帧完整解码、时长30秒、浏览器播放及多点跳转；海报1800×2400，6格文案无溢出。

### 宣传素材第三版：近景与60秒配音（2026-11-24）

用户反馈六宫格“三维总览”模型太小、视频片段过短，并明确选择约60秒、中文配音、字幕和音乐。本次重新录制7个章节，按1倍速播放：三维8秒、平面6秒、家装漫游8秒、毛坯漫游11秒、四时段9秒、装修对比7秒、设置11秒。输出`mobile-feature-tour-60s.mp4`（1080×1920、30fps、1800帧、H.264/AAC、fast start），`mobile-feature-tour-60s.srt`与封面。Windows Huihui Desktop合成普通话14句，按实际语音长度同步字幕；原创96 BPM振荡器钢琴琶音/低音配乐，无第三方采样，解说时音乐降低。

`app-features-six-grid-v3.png`在实际网页中再拉近三维相机，旋转后截图，保留完整户型。像素比较确认只改变第一格手机截图，其余五格、全部文案与第二版一致，阳台关灯同视角昼夜分屏保留。原始录屏与制作/验证脚本在未提交的`work/mobile-promo-r3/`和`work/*promo-r3*`；应用源码、`docs/index.html`、个人设置与烘焙均不变。媒体规格和本地证据为`assets/promo/mobile-v14.2/media-info-60s.json`及`revision-3-validation.json`。

新版仅提交推送`main`，公开测试素材路径为`/preview/main/promo/mobile-feature-tour-60s.mp4`及`/preview/main/promo/app-features-six-grid-v3.png`。正式根目录仍由`release`提供；未获正式发布要求不推进release。仍是Chromium手机视口录制，不代表物理手机或微信真机验证。

素材提交`b6d4729`已推送，测试链接MP4/PNG/SRT均200且与Git提交逐字节一致；390×844手机视口公开测试页219/219贴图，60秒MP4有声解码/播放及54秒跳转通过，PNG1800×2400，无页面错误。见`revision-3-public.json`。音频测量约-17.5 LUFS、真峰值-2.9 dBFS；本地1800帧完整解码、14处跳转、字幕无重叠和海报差异范围检查通过。正式release仍为`102bb16`。

## 后续 TodoList 跟踪（2026-11-24）

用户要求将五项后续目标整理为可追踪文档。新增 [TODO.md](TODO.md)，固定编号 T01 效果提升 / 专业展示、T02 其他户型适配、T03 小区效果展示、T04 家具可配置、T05 墙可拆可增。总览统一维护状态和下一步，各项列出现有基础、可勾选子任务、验收标准和依赖；通过进展记录关联后续提交与验证证据。五项初始状态均为“待开始”，优先级、负责人和排期待定。

README 增加入口，REQUIREMENTS 第43项记录原始需求。本轮为文档变更，应用源码、生成页面、图纸和烘焙数据未变；后续继续任务时同步更新 TODO 状态与记录。

## 仓库展示首页与维护说明分离（2026-11-24）

按用户确认新增 `.github/README.md`，GitHub 仓库页优先展示此文件。面向访客提供“开始看房”、家装A、平面图、赞赏支持、60秒视频封面/链接、近景六宫格、功能与资料入口；相对资源路径按 `.github` 目录使用 `../`。最新视频/字幕/六宫格下载链接使用现有 `/preview/main/promo/` 地址，明确为新版素材预览；看房入口仍为正式根网址。

根 `README.md` 改为项目说明与制作规范，集中维护源码职责、构建、建筑/家具/渲染/媒体规则、重烘焙顺序、按范围验证、main/release发布及隐私资料边界；保留 TodoList 与各文档入口。`context/DEVELOPMENT.md` 更新首页引用、当前目录和发布说明，明确其他版本内容的历史性质。仅变更 Markdown，不修改应用或媒体成品、不构建或重烘焙、不推进release。

本地验证：GitHub官方Markdown API的GFM输出在1280×900和390×844视口显示，两个README均无页面横向溢出，首页3张图片全部加载，视频/看房链接保留；65个相对链接目标存在。记录为`validation/repository-readme-layout.json`，临时渲染HTML与截图在`work/readme-home/`。本地CSS近似GitHub排版，实际仓库展示在推送后另行核对。

文档提交`f1aaef1`推送后，实际GitHub仓库桌面/移动页均显示宣传首页标题与六个内容分区，3张图片全部加载、正文无横向溢出，视频封面及根README链接正确；根README可单独打开维护标题。main部署元数据为该提交，release仍为`102bb16`。结果见`validation/repository-readme-public.json`；实际页面截图保留在`work/readme-home/github-home-*.png`。

## 宣传素材第四版：自然亲切配音（2026-11-24）

用户反馈第三版Huihui Desktop语音生硬，要求柔和亲切的女声或男声。本轮选择Microsoft在线神经普通话女声`zh-CN-XiaoxiaoNeural`，目录人格标签Warm，rate -6%、pitch -1Hz；解说改为口语化整章合成，保留句间韵律，不使用语音变速。通过`edge-tts`客户端生成，只有公开宣传稿发送至在线语音服务；依赖安装在未提交`work/neural-speech-runtime/`。

新成品`mobile-feature-tour-60s-soft-voice.mp4`及同名SRT保留60秒原画面/7章/22–33秒毛坯漫游；从第三版无字幕画面重新烧录14条词语边界对齐字幕，原原创音乐在说话时平滑降低。规格仍1080×1920/30fps/1800帧/H.264/AAC/fast start。旧视频、封面、六宫格和应用均保持，`.github/README.md`视频及字幕链接改为新文件。中间文件在`work/mobile-promo-r4/`和`work/*promo-r4*`。

元数据为`assets/promo/mobile-v14.2/media-info-60s-soft-voice.json`，本地结果`revision-4-validation.json`：全帧解码、桌面/手机视口播放与音频解码、每视口14处跳转通过，无字幕重叠，各章语音原速完整容纳；原混音约-15.2 LUFS，真峰值-3.4 dBFS，解说与降低后的音乐整体RMS差约25.5dB。仅推送main、检查测试素材，不推进release。

第四版素材提交`12ca9ac`上线，视频和字幕200且与提交一致；实际GitHub首页已指向自然女声版，桌面/手机视口均有声解码、播放和多点跳转正常，见`revision-4-public.json`。随后用户指出画面闪跳，以下第五版为当前最新。

## 宣传素材第五版：修复录制闪跳（2026-11-24）

用户指出19–20秒跳变。逐帧定位到旧片19.367–19.600秒界面与场景同时瞬间放大，1800帧上方UI时间中位数检查另发现35.467–35.567秒同类问题。与录制中的`page.screenshot()`采样对应，录屏期间截图造成临时像素/视口缩放，原始录制已有，不是配音或视频拼接的章节切换。

重新采集全部7章，录屏大小390×844匹配CSS视口，deviceScaleFactor仍2，期间不截图，只读取诊断；采样均390×844/画布780×1688/219贴图，毛坯无家具且可通行、关灯阳台固定相机。新文件`mobile-feature-tour-60s-v5.mp4`及同名SRT；保留60秒原章节、自然神经女声、音乐和14条同步字幕。媒体规格`media-info-60s-v5.json`，本地检查`revision-5-validation.json`；中间文件`work/mobile-promo-r5/`与`work/*promo-r5*`。`.github/README.md`入口更新至v5；应用源码、建筑、烘焙和六宫格保持。

新片1800帧全部解码，上方UI 15帧中位数差异最大约1.043/255（旧异常峰值45.177），整张手机画面最大约2.82/255；两个阈值检查均无瞬时闪跳候选。全片自动扫描、各章及19.5/35.5秒附近目视复核、桌面/手机播放与22处跳转验证；仅推送main并检查公开测试素材，不推进release。

第五版提交`d2c4b47`已上线，MP4/SRT均200且与提交逐字节一致；实际GitHub首页两个视频入口已指向v5，桌面及390×844手机视口公开播放、音频解码与多点跳转通过，无页面错误，见`revision-5-public.json`。v5与第四版解码音频SHA256相同，女声/音乐/时序完整保留。release保持`102bb16`。


## V16.1 画质分支模型接缝（2026-11-25）

`feature/render-quality` 在 V16 家装 A 重建基础上修复管件开放端、旋转件轴心退化、灯罩内壁缺口、被褥错边 / 悬浮，以及水槽与橱柜收口。16 类 / 220 个实体部件的 high 与 mobile 导出逐件闭合，无开放边 / 非流形边 / 退化面 / 绕序和法线错误；台面每档4386覆盖射线无缺口。量化采用模型共用网格；窗帘双面材质与实体家具隔离。详见 ASSET_REBUILD.md 最新节和 validation/rebuild-topology.json。

建筑快照、219张烘焙、原家具布局保持。报告新增10对WebGL资产近检，刷新12对实际房间截图和4张明确标注的离线棚拍。版本16.1，PC/手机库三角形128064/76672。使用隔离工作区，未改动主工作区的阳台任务；仅推送feature测试页，不合main/release。工业级整体与真机微信仍待验收。


## 家具装配、阳台洗漱角与轻微玻璃反射（2026-11-25）

修复茶几边条、餐桌支柱、餐椅座盘/横撑/扶手/曲背固定件、沙发横撑，以及电视柜、衣柜、餐边柜、厨柜、书桌、浴室柜与吊灯的连接。按实际导出包围盒落地及贴墙，配件随主件移动；茶几支承在地毯表面。电视柜北侧保留书房房外推拉门停车区，未强行贴墙。床头/柜背及其他可贴墙家具间距均小于1mm；床三侧和所有门型检查继续通过。

阳台洗烘改为独立 Blender 模型，按小米官方照片方向制作白色箱体、深色门圈/玻璃和简洁控制区；烘干机官方参考为银色，场景颜色统一为米白。旁侧新增连续闭合陶瓷台盆、地柜、龙头、镜面、上柜和工作灯饰条；两柜沿东墙接齐、正面朝西。参考与配色说明见 references/interior/laundry-corner.md。台盆与镜柜共用墙面支承，不移动建筑墙/门。

8块建筑窗玻璃在不可变烘焙快照捕获后分配独立材质，opacity .21、roughness .12、metalness 0、房间反射强度 .30；保留深度写入关闭与通透感。沿用分房间 PMREM、线性 HDR/降级和现有轻量档策略，无额外外部资源。建筑133 mesh/roof130、219烘焙、墙线、门洞、uv2及快照保持，无建筑重烘焙。

18类资产、330实体部件的high/mobile导出（合计660份）逐件闭合，开放边/非流形边/退化/绕序/反向法线均0。新增 verify-furniture-assembly.py 对实际导出两档做BVH交叠、实体包含与采样最近距离检查，18类各自一个装配连通组、未见脱离部件；0.7mm容差，有限采样不代表任意自交和施工验收。verify-compact-scene.cjs检查46项贴墙/支承记录、柜间接缝、阳台通行、玻璃参数与反射实际像素贡献，并采集PC/手机视口昼夜24对网页对比。

验证：compact-after.json、furniture-assembly.json、rebuild-topology.json、compact-decor.json、compact-render-quality.json、compact-mobile-compatibility.json。Chrome/WebGL1、Windows WebKit、手机横竖屏/微信UA、HDR/depth缺失回退、保存设置、219贴图、屋顶、7门闭合/扫掠及家具净空均通过；未代表物理手机微信。模型库18类、驻留PBR仍13张，家装条目40（包含配件分组）。HTML约11.54MB。实际效果与证据页为quality-report/compact.html。仅推送main，release保持独立正式发布。

功能提交`78fc9f1`已上线main。公开HTML规范化SHA256 `62316cff0d579aedcc5f010e295f985341aefdb7889f981eaff7c443c5a2e2b8`与Git装配一致；18模型/13PBR/219烘焙、PC/手机模拟/WebKit、离线带家具、设置隔离及本轮细节、24对报告通过。见compact-public*.json、compact-report-public.json与compact-deployment.json。正式release保持7b53b23，本轮未推进；随后证据提交不改应用内容。


## Cycles 固定状态光照、AO、反射烘焙（2026-11-25）

按用户要求实施离线外部工具烘焙。`scripts/export_static_bake_scene.cjs`从真实网页导出完整建筑、默认门与毛坯/high/mobile家装；`scripts/bake_static_cycles.py`用Blender5.3 / Cycles OptiX生成256采样、4次漫反射反弹的照明。4时段×灯开/关×bare/A共16状态，以天光、三向太阳、灯具线性分量因式化保存。建筑1024²图集、家具high/mobile独立顶点照明与AO，2布局各10个房间的5分量256×128反射图，共124张数据PNG。照明sqrt(linear/8)，AO线性；反射合成后转RGBE仅作为输入，再由现有PMREM生成线性目标，没有透明混合写入RGBE。

新增`src/static-lighting.js`，固定状态下替换旧漫反射，不重复叠加；全场景AO轻量用于环境高光/家具填充，静态生效时屏幕AO不再合成。天空、太阳、灯强度控件继续分别缩放，黑夜关灯只有弱夜空。旧219建筑烘焙、墙线/门洞、几何快照和uv2原样保留，作为固定状态之外的回退。没有恢复运行时路径追踪。

参考固定门状态：入户关闭、6房门平开且打开；按毛坯/A原定墙顶地底色烘焙。改变门状态/门型/透明、墙顶地材质或隐藏天花板时禁用固定数据，恢复旧照明/动态反射，个人设置不被覆盖。反射只对应房间固定点及基础材质，不精确覆盖任意视角、外部城市全细节和任意材质变化。首次解析/解码会暂用旧照明，缓存后状态切换约几十毫秒（本机模拟短时观测，非真机承诺）。Float32影像缓存限制48MiB；单HTML约23.93MB，加载体积显著增大，真机持续性能仍待验收。

124张PNG、每布局6个图集基、10×5反射图、134488 high/93926 mobile独立家具采样；实际附着high124mesh/709416顶点、mobile124mesh/466044顶点。`validation/verify-static-bake-data.cjs`核对影像及全部采样下标/脚本哈希；构建另校验烘焙脚本及墙线、原快照、家具源码/模型和太阳输入哈希，拒绝过期资源。`assets/static-bake/`保留导出、可编辑blend、原数据PNG和内嵌包。

`verify-static-lighting.cjs`覆盖Chrome桌面/手机/缺HDR-depth/WebKit的全部16状态、开关灯与昼夜像素变化、48张新实际画布、改门/材质/天花板回退、刷新保存与横竖屏。`static-lighting.json`、`static-bake-data.json`、`static-render-quality.json`、`static-decor.json`保存结果。48对/96张实际网页对比见quality-report/static-lighting.html，包含PC/手机、客厅/主卧/厨房/阳台6组代表状态；前后相同相机/曝光/材质，无AI重绘。仅main开发，release不推进。

静态光照功能`83f8ad1`已上线main。公开HTML规范化SHA256 `b3483ec26903532a57c9ae453dd51fc3027138777a9aaafd56238a8ae5dcc76c`与Git装配一致；4类引擎/扩展环境各16状态、新光照/反射、回退、设置与横竖屏及96图报告均通过。见static-public.json、static-report-public.json和static-deployment.json；正式release仍7b53b23，后续证据提交不改已测应用。


## 室内过亮：灯光与曝光对比（2026-11-26）

用户要求两种方式都测试并给效果对比图。本轮保持应用默认参数及个人保存设置，独立测试灯光70%/50%与相对曝光80%/65%，保留100%基线。曝光通过采集脚本路由注入的临时诊断钩子调整renderer，灯光使用原有lightPower控件；未增加运行时入口、未改应用HTML、烘焙、材质、模型或墙线。报告/截图变化无需重构应用或重烘焙。

`validation/capture-brightness-comparison.cjs`用同机位/时间/家装A/材质，在Cycles光照重组和对应房间PMREM更新后采集。PC1280×900、手机390×844/微信UA模拟；客厅/主卧/厨房正午与夜晚开灯，加客厅正午关灯对照，每组5档，合计70张真实WebGL画布。`scripts/compose_brightness_comparisons.py`仅统一缩放和排版，生成4张2448px宽并排JPG，未后期改亮度或补光。影像、相机、实际灯光/曝光和像素均值见brightness-comparison.json；原图和合成图在docs/quality-report/brightness/。

观察建议优先灯光50%、曝光不变：压低室内墙顶/白柜而保留自然光与窗外；70%为更温和方案。曝光65%也能压暗，但室内/窗外/暗部一起降低，正午关灯时继续影响自然光。夜晚客厅画面加权像素均值约180.4→149.8（灯50%）/161.3（曝光65%），只是显示像素统计，不是照度。正午关灯时降低灯光滑块的画面均值不变。该建议用于用户挑选，未擅自改默认。

`quality-report/brightness-comparison.html`提供桌面/手机、昼夜/关灯、三房间、四调整方案对比滑块、5档原图及4张下载总览；`verify-brightness-report.cjs`在1280/390宽各56种对比，70图/4总览、交互及链接/无溢出检查通过。219原烘焙/13PBR、固定照明与反射均有效、快照一致/屋顶0缺口、零JS/Shader错误和外部依赖请求。手机均为模拟。仅推main报告，不推进release。

亮度对比报告`c3415f5`已上线main。70原图/4总览逐字节匹配本地，公开PC/手机宽度各56组对比、滑块/原图/链接和无溢出通过；见brightness-public-assets.json、brightness-report-public.json和brightness-deployment.json。应用默认/HTML及烘焙保持，release未推进。


## 稳定墙顶斑驳与陶瓷曲面修复（2026-11-26）

用户报告静态照明已加载后的正午关灯云团暗块，以及陶瓷盆沿/四角/马桶的三角折痕和放射纹。本轮诊断关闭反射/凹凸后仍可复现；原256采样天光噪声、稀疏曲面/法线与低能8位顶点照明量化共同造成异常。先提高面数和采样后，暗处仍出现多边形色带，最终将建筑和家具数据以及运行时建筑组合全程保持16位，真实网页中平顺过渡恢复。

建筑2048采样，关闭自适应提前终止；独立UV区域内对天光/灯光线性HDR数据进行OIDN RT HDR降噪，太阳独立保留。家具1024、AO256采样；陶瓷照明按35mm邻域和法线点积>.86有限平滑，不改几何/反射法线。16位sqrt线性辐射以相邻像素高/低字节PNG保存，Canvas先解码再组合；建筑GPU图集为1024×2048双字节平面RGBA8，highp采样重组，无浮点纹理扩展依赖。解码缓存仍48MiB，未恢复运行时路径追踪。

阳台台盆盆沿/四角/盆底规则细分并控制平面法线；浴室盆体128径向段及更多轮廓环，两件手机档保留曲面。陶瓷独立porcelain材质，无织物/石材凹凸；马桶采用该材质并提高球面细分。新模型18类/330部件，每档逐件闭合和装配检查保持通过，实际平面盆沿采样法线倾角0°。不改变建筑墙线、门洞、家具位置和原bake-source快照；旧219建筑图保留，重新导出新的Cycles完整场景并生成124张照明/AO/反射图。

实际效果 `quality-report/surface-fixes.html`：20组/40张WebGL前后画布、3张并排图，PC1280×900和手机390×844，同机位/曝光/灯强度；正午关灯覆盖客餐厅/主卧/卫生间与3件陶瓷，夜晚原灯强度检查3件陶瓷高光。先等static enabled及probe ready，再等3帧截图，无后期阴影或亮度处理。灯光/曝光对比页保持，用户尚未选择新默认，本轮默认值不变。

本地验证：surface-before/after、surface-bake、ceramic-surfaces、surface-static-lighting、surface-render-quality、surface-decor、surface-offline、surface-report-layout及rebuild-assets/topology/furniture-assembly。Chrome桌面/手机/缺HDR-depth/Windows WebKit共64固定状态、改门/材质/顶面回退、保存与横竖屏、219图/13PBR、屋顶0缺口、门扫掠/闭合/家具通道和单HTML离线均通过。未变屋顶内部典型高频残差中位数降低约73–80%，平均天光能量变化<0.2%；全区RMS受真实阴影边界影响仅降低约5–8%，该指标不等于视觉评分。真机微信仍待实际检查。

自包含HTML约40.0MB（39,950,766字节），比前版约24MB增加；高精度数据带来首次加载和解析成本，模拟通过不代表物理手机持续性能。应用规范化SHA256为 `d73e873ce48d82723de78bc707d6d2891a9f8d77f0aa64a72199900bf79b97fe`。仅推送main并检查公开测试页，release保持7b53b23568d18550822fbf98fb5f42e5cda60487。


修复提交 `ca184640cfedf10ebca26a2f8e0625a508aa0651` 已推送并部署。公开main HTML SHA256 `db9bd657259dc26d67523c768b1d98f10fcaad429005296b0dcf1289db8585cd` 与本地按Pages标题/设置命名空间转换后的内容一致。公开Chrome桌面/手机微信UA20机位、static 16位/反射加载及报告两宽度各20比较通过，43张图片逐字节一致，2份JSON按Git LF换行规范一致；无脚本/Shader错误或外部依赖请求。见 `validation/surface-public.json`、`surface-report-public.json`、`surface-public-assets.json`、`surface-deployment.json`。正式release仍7b53b23，HTML hash仍5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9。后续证据提交不改变已验证应用与图片。


## 过曝与模型穿插 / Z-fighting（2026-11-26）

用户反馈仍过曝且部分模型穿插。前轮仅做亮度试验未实际改变默认，本轮已实施：`interiorLighting.fixtureGain=.5`、`exposureGain=.8`。真实灯、发光灯罩/饰条、新旧漫反射和房间反射使用一致的灯光基准；原`lightPower`与全部个人保存控制保持，刷新180%仍为180%但有效灯能量按新基准计算。室内曝光夜晚.9504、正午1.04512；总览按原preset、平面.87。改门/材质/顶面回退也应用相同校正。公开诊断`houseViewer.lightingCalibration`可读用户倍率/有效灯能量/曝光。

衣柜顶/底板缩入侧板、背板内侧；餐边柜底板、洗烘柜层板、阳台台盆柜底板和厨房柜体板件按实际厚度收口。餐椅后扶手端面埋入连接座4mm；书桌横撑缩入立柱。厨房北台面原四块相交条改为单个闭合实体，保留真实水槽开孔，右端缩短30mm与东台面相接，柜体/柜门同步收短。门框竖边终止于横边/门槛，消除顶部共面叠面；门洞/门轴/原建筑快照/墙线未改。未使用全局polygonOffset、改双面或移动建筑墙掩盖。

新模型18类327部件，high/mobile合计654份、269524三角；开放边/非流形/退化/绕序/反法线0，装配各一个连通组。北台面每档4284覆盖射线无缺口。通过`asset-rebuild.js`和decor merge保留部件范围，`scripts/export_surface_audit.cjs`导出实际组装三角供`verify-exposed-overlap.py`法线射线抽样：原high26/mobile27近共面家具候选降至0；厨房台面原29.9997mm交叠变high0/mobile0.102mm接缝。数据在exposed-overlap.json；该抽样针对18类重建资产的保留实体范围，不是全场任意自交证明，原墙体底面/隐藏装配接触不作全零承诺。导出中间文件仅work/exposure-overlap，未提交。

按新家具/门框重新导出完整Cycles场景，全量重生成124图，high143004/mobile102692独立样本，16位编码/缓存、独立chart降噪保持，旧219图不变。应用单HTML39,952,908字节，SHA256 fc062aba2a76635068df24cbc5f527640ebe79d0abae3c9f3a2f93febac8db45，自包含/WebGL1，未加外部请求。

`quality-report/exposure-overlap.html`含48组正常前后对比（96张，PC/手机×昼夜×8房间+4近景）及4处×3横移机位×PC/手机前后诊断48张。诊断仅把各实体换固定颜色，几何和深度不变，用于观察衣柜条纹/台面交叠；不进入家装页。相机、角度、FOV、灯光滑块100%一致，曝光变化确为.8。正常图等待static enabled和probe ready再等3帧，无亮度修图；3并排图仅裁切缩放排版。夜晚桌面高亮像素占比（>=245）厨房18.62%→0.54%、卫生间14.11%→0、阳台台盆7.86%→0，显示像素统计不是照度。

本地验证：exposure-overlap-before/after、overlap-motion-before/after、exposed-overlap、exposure-calibration、exposure-static-lighting、exposure-render-quality、exposure-decor、exposure-report-layout、surface-offline及模型相关结果。Chrome/触控微信UA模拟/缺HDR-depth/Windows WebKit共64固定状态、昼夜开关/自定义表面与门型回退/保存/横竖屏、219图/13PBR、屋顶、门扫掠闭合、床三侧与家具通道和离线通过。报告1280/390宽各48正常比较、24诊断机位及滑块/链接正常。旧亮度与曲面页保留原图，增加历史基线提示并链接当前校正。仅main，release7b53b23保持；手机均为模拟，真机持续性能仍待验收。


功能提交 `32a37de28fff38e2186aba28621386e8b461d613` 已部署main；公开HTML SHA256 `7dc5e1967b803f86318e2b15700e7bdf842117dc7fd9847e0595a11a4bb2fec1` 与本地Pages转换内容一致。公开桌面/手机48实际机位、灯光基准/曝光校正、180%保存刷新、关灯/顶面回退及报告两宽度各48正常比较/24诊断机位均通过，无脚本/Shader错误或外部依赖。147张图片逐字节一致，4份JSON按Git LF规则一致。首次公共CDN一文件503和大HTML30秒下载超时，降低并发/延长下载时限后检查完成；单HTML约40MB的加载成本仍存在。见`validation/exposure-overlap-public.json`、`exposure-calibration-public.json`、`exposure-report-public.json`、`exposure-public-assets.json`、`exposure-deployment.json`。release与feature保持，后续证据提交不改应用。

任务期间已有复审提交420dba8进入同一main历史，已完整保留。其VIS-01对应的默认过亮已在32a37de实际校正；VIS-04原自定义门状态回退按既有约定保持。VIS-05枕头前沿/角部黑斑在新版本正午关灯近景仍可复现：关闭反射后保留，暂时统一家具顶点照明后消失，说明应继续检查烘焙顶点照明/AO与近接缝采样，不能将其标为本轮Z-fighting修复完成。诊断原图在work/exposure-overlap/pillow-*.png，未处理最终截图。本轮未修改床品几何/材质，T01与真机整体验收继续保持进行中。

## 家具贴墙与床头柜朝向（2026-11-26）

电视柜原后空约302.5mm，默认书房平开门下改为贴study-south内沿z2.9575，同时向东约65mm避开原墙角补片123（x1.70–1.78/z2.9575–2.99），范围x1.78–3.23000005。电视/屏幕/台面物品同步平移，保持支撑。为保留可选书房外挂推拉停车空间，新增独立合并层：切sliding整组前移130mm，切回hinged贴墙；阻挡范围和诊断同步。保存sliding刷新保持，切回hinged后全部家具重新匹配固定烘焙。门扫掠验证按实际门型对应布置计算，并另以真实当前家具位置检查，未排除电视柜碰撞。

次卧衣柜位置本已在北/东墙角，改平贴墙的右侧板和背板边缘，避免圆角退让。high/mobile分别从北、东两侧各9条实际网页射线检查接触面，最大偏差小于0.1mm。主卧床头柜绕Y+90°朝东，深/宽方向交换，台灯、书本同步；柜背仍贴西墙x.09，范围z11.085–11.535，床三侧通行保留。

新场景完整导出并重生成124图，high142804/mobile102492独立家具样本；原133mesh/roof130建筑快照、墙线/门洞和219张回退烘焙不变。WebGL1单HTML39,958,984字节。12组前后对比、24张真实WebP画布及一张并排图见quality-report/furniture-placement.html；仅缩放编码排版，无曝光后期处理。验证见validation/furniture-placement-before/after/decor/static/report.json及rebuild-topology.json、static-bake-data.json。Chrome桌面/手机/缺扩展/Windows WebKit共64固定状态，4种移动视口/旋转、设置/门型保存、全门型扫掠和建筑墙碰撞通过。手机均为模拟；VIS-05及整体真机验收仍待完成。仅main，不推进release。


## 卫生间重做与厨房水槽嵌平（2026-11-26）

前项家具修改40d1462已推送并公开验证，证据furniture-placement-public/public-assets/deployment.json。用户随后追加卫生间马桶/洗手台/淋浴间重做，明确选择窄边透明玻璃淋浴房；再指出厨房洗菜盆错位、光影异常并强调盆口与右侧台面要同高。本轮保留前述家具修改和A风格，原墙、门窗、基本分区不改。

模型库新增toilet/shower至20类429实体，high/mobile合计858份、323094三角，闭合/非流形/退化/绕序/反法线均0。洗手台为悬浮双抽木柜、一体内凹盆、墙出龙头、竖砖背板及背光镜；马桶有连续陶瓷壳体/座圈/支撑/桥接/冲水键与前倾掀起的盖板，盖板避水箱。淋浴房8mm玻璃、18mm窄框、铰链/把手/磁封、低挡水边、线性排水槽、顶喷/手持花洒/软管/混水器/置物架齐备，透明材质FrontSide、opacity .13、depthWrite/castShadow false。卫生间踢脚线及窗台改浅石色。

独立淋浴花洒/架体经真实壁座接触北墙，未强加穿过空间的杆件使所有物体连成一块。导出parts记录wallMount，装配验证只在真实支座到声明平面误差<.7mm时承认该组受墙支承；其余悬空组件仍失败。新淋浴房3组（框/底盘/玻璃，花洒，置物架），其余各资产1组。排水盖、龙头底座和花洒夹座等意外悬空间隙同时消除。

厨房旧龙头仍沿早期小盆坐标，出水口比当前盆中心偏东约95mm、偏后约140mm。现在盆/开孔/柜体统一中心，出口x≈4.925/z≈.395，基座同x。水槽规则高密度环带、独立平面法线、roughness .42/metalness .92不锈钢，替代旧角部折痕。盆沿下移4.5mm嵌平，台面做真实承托凹槽、2mm密封边；高/手机实际网页盆沿、北台面、右台面均y=.9390000105，检查容差.15mm。没有叠共面顶面遮掩落差。北台面4284射线各档0缺口，实际组装近共面抽样两档0组、L台面接缝均0mm；该抽样不是任意自交的数学证明。

最终画布曾暴露新淋浴底盘仅四角采样、全被挡水边遮挡导致插值发黑；底盘改12×12闭合格网，两档保留169个顶面位置。重新全量烘焙后桌面/手机中心照明和实际昼夜画布复核，底盘恢复正常，未增加曝光/移除挡水边来掩盖。新Cycles124图，high154802/mobile113227独立采样；原建筑133mesh/roof130/219图及墙线/门洞保持。单HTML42,106,390字节，规范化SHA256 4fe7490253a0b21b385cce8ef38b680ff89bf47ef125b835c2b6fd7bff2faaba。fixtureGain .5、室内exposureGain .8和所有个人保存设置保持。

报告quality-report/bathroom-rebuild.html包含24组前后同机位（PC/手机×昼夜×整体/洗手台/马桶/淋浴/水槽/盆沿）48张真实WebP和2张并排图，仅编码/缩放排版。等待static enabled和probe ready再等3帧；前后相机/角度/FOV/亮度校正一致。验证入口capture-bathroom-rebuild.cjs；其数据含玻璃、实际盆腔、盆/出口中心、台面高度、169样本与中心照明。辅助结果bathroom-topology/assembly/overlap/static/render-quality/report/decor.json、rebuild-assets.json、surface-offline.json和static-bake-data.json。Chrome桌面/手机/缺扩展/Windows WebKit64固定状态与回退、13PBR/219图、屋顶0缺口、门与通道/保存/移动适配、单HTML离线及Pages装配回归。手机为模拟，整体真机验收和VIS-05枕头黑斑仍待完成；不推进release。


## 2026-11-26 · 卫浴重做与厨房水槽齐平公开验证

功能提交 `db310ade97490b4c81dde927ca49dac5fe14ff97` 已部署main。公开HTML SHA256 `f9b540870066846bf9fb7e77c2b9dcf90a7a15c0718dc5ab80f45bda0555b89d` 与本地Pages装配内容一致；原始构建为42,106,390字节、SHA256 `4fe7490253a0b21b385cce8ef38b680ff89bf47ef125b835c2b6fd7bff2faaba`。

公开PC/手机共24实际机位检查通过：盆沿/北台面/右台面高度差均0，盆/出口中心误差小于0.1mm，淋浴底盘169个顶面位置与实际中心照明、玻璃透明/深度设置和门净空正常；电视柜贴墙、次卧衣柜两墙接触及主卧床头柜east朝向保留。报告1280/390宽各24组切换、图片和链接正常，50张图片逐字节一致，HTML/JSON按Git LF规范一致，共52资源。证据`validation/bathroom-public.json`、`bathroom-report-public.json`、`bathroom-rebuild-public-assets.json`与`bathroom-deployment.json`。后续证据提交不改变已验证应用和图像。

release仍`7b53b23568d18550822fbf98fb5f42e5cda60487`，正式HTML哈希仍5057ce9c7ddd0471b0f06fa52efa4ca20582bbc755d804a1fe8c5f2b6a7311a9，feature历史预览保持。没有正式发布；手机为浏览器/微信UA模拟，未真机验收。单HTML约42MB的首次加载成本仍存在，VIS-05枕头黑斑不在本次修复范围。


## 暂停保存与账号同步，转待办T06（2026-11-26）

用户指出易用性不足，明确暂时关闭“保存与账号同步”并转待办。main移除该面板全部DOM和专用CSS，不显示登录/连接/冲突/导入导出控件；新增简短说明“当前调整仅在本次浏览中生效”。通用相机保存图片继续使用，家具/卫浴/嵌平水槽与渲染参数保持。

settings-storage.js通过显式enabled:false在绑定任何保存事件、定时器或云认证/同步前返回，只读恢复有效guest记录；若原公开/本地配置和缓存账号所属项目一致，优先只读恢复该账号的本地payload，不刷新令牌、不使用账号访问网络、不修改session/config/记录。无有效缓存时使用默认值，损坏JSON/存储被浏览器禁止也可正常启动。已有记录和pending/revision原字节保持；不注册storage/focus/online/pagehide监听，新调整刷新后不保存。诊断storage.enabled=false/suspended=true/restoredFrom为defaults/guest/account，不暴露账号、令牌或设置内容。

T06新增为待开始，子任务为简化本机/账号/恢复流程、明确保存状态、重做冲突/迁移与桌面手机真机易用性验收。AGENTS、需求70、README、GitHub访客引导和cloud部署资料同步标明暂停；恢复必须另获用户实施要求。此需求覆盖早期“所有调整自动保存”的描述，旧选择仍保留。

validation/verify-storage-suspended.cjs包含5种纯函数边界（空/游客/账号/损坏/存储禁用）验证无DOM访问、写入、网络或事件/定时器；实际Chrome桌面、手机微信UA与Windows WebKit检查旧记录只读恢复、改灯强/画质/时段后刷新不写入、在线/聚焦/离开事件无同步、正式/预览键隔离、三模式/画布/屋顶/建筑快照与通用截图。browser测试使用专用模拟记录，不读取用户真实会话。核心结果storage-suspended.json，家具门/通道/4移动视口/方案材质即时切换为storage-suspended-decor.json，HDR/depth缺扩展与画质切换为storage-suspended-render-quality.json，独立单HTML为surface-offline.json。Pages8项装配检查通过。

保存相关回归按storage.suspended分支检查刷新回默认/不持久化，启用状态仍保留旧断言；覆盖decor、render-quality、static-lighting、furniture-placement、balcony、exposure-calibration、room-refinements、mobile-compatibility。实际核心新测试仍专门验证旧记录恢复和无写入，不能以跳过保存测试代替暂停验收。模型和124/219烘焙均保持，无需重烘焙；重新从模板构建单HTML42,104,622字节。仅推main，release保持。


## 2026-11-26 · 保存与账号同步暂停公开验证

功能提交`f514f641a1fbbe2872422de0739065a5eaa35469`已部署main。公开HTML SHA256 `1872aaec31139b5e939ec039268e13e5d0d292b9c2a7c6c66840b692ccea8f32`与Pages转换后的本地内容一致；原始规范化HTML hash为4685302864d7ed6efe6caeb604d50f5f3f976107326b754b9cd023dbc0dc24ff，逻辑UTF-8构建42,104,622字节。

公开Chrome桌面、手机微信UA、旧游客/旧账号模拟记录与Windows WebKit均通过：入口完全移除，显示本次浏览说明；原记录只读恢复，新灯强/画质/时段修改和online/focus/pagehide事件不写入、不联网，刷新恢复原记录，三视图/屋顶/建筑快照/手机旋转及通用截图正常。无JS/Shader错误或外部资源请求。证据`validation/storage-suspended-public.json`、`storage-suspended-deployment.json`；只使用隔离的模拟缓存，未接触用户实际账号。后续证据提交不改应用。

T06为待开始，保存/账号同步重新设计与恢复需用户新要求。release仍7b53b23568d18550822fbf98fb5f42e5cda60487，正式HTML hash5057ce9c…，feature历史预览保持。未正式发布，手机为模拟。


楼号修订本地验收：417资料、38来源、67PDF链接、21页/18图已渲染查看；四宽目录与图册、8组实际WebGL位置/家庭/无写入、1514资源及Pages11项通过。新增references/phmt/building-number-20261202/，正式release保持；原G01/P03及室内资产/烘焙不变。需以NUM-01边界解释后三栋暂定关系，勿再次把旧passed当最终门牌证据。


楼号修订公开验收：功能提交2078e71d5d9132ecd700141d3c2384d10767aa65已部署main。公开三应用入口与1514项runtime共115100838字节全部匹配；新编号资料库9资源（含3张原下载图和ZIP）逐字节匹配；当前图册83资源、21页/18图、417项目录/38来源、4宽/67PDF来源注释与原件页码入口通过；8组桌面/390手机真实WebGL位置、A/B/C、24层、夜晚常亮及0保存写入通过。正式release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。证据validation/building-numbering-{public,deployment,archive-public}.json及current-atlas-public.json。手机为浏览器模拟，后三栋仍是图面配准暂定，不因程序验证通过而升级为正式门牌核准。

本轮本地验收：21页PDF逐页渲染目视，18图字体边界/图像/墙门/楼栋覆盖检查为0；13个可见提升方案对象与原PDF JPEG字节完全一致，6个mm DXF重新读取审计均0错误0修复；417目录、38来源、67PDF来源链接、104公开资源、102资源hash/103ZIP成员及四宽浏览通过。完整报告约5.7MB；矢量斜线避免打印栅格pattern膨胀。05ab15e基线下原件、src、assets、plans和全部三维运行资源无改动。证据atlas-drafting-{local,scope}.json、current-atlas-{local,archive}.json。

公开验收：dfbf4f506046b9c9ef0a6a76270d6b02a9bc8d76已部署main。104资源逐项匹配，21页/18图、417资料/38来源、6CAD下载、四宽与来源入口通过；18图实际字体无互撞、无覆盖图像/墙门/楼栋、无越图框。13原JPEG字节不变。公开三应用入口按Pages隔离装配比对一致；release640878b保持。证据atlas-drafting-{public,deployment}.json及current-atlas-public.json。后续证据提交不改图册或应用。

公开验收：报告提交af2df5f合并远程图册更新后，以8e320d308c47ab999119396c143fcee2ca04a1a2部署main，[Actions 46890554098](https://github.com/aimspike/HangZhouPHMT/actions/runs/46890554098)成功。在线报告443个内容文件及manifest与本地逐项匹配；1440/390/320/740四视口各6组昼夜户型对比、六类筛选、翻页及图片通过，0页面错误/横向溢出。公开三应用入口按Pages装配与审计基线一致，release仍640878b。证据validation/effect-audit-20261202-{report-local,report-public,deployment}.json。后续此证据提交不改变应用或报告内容。


2026-12-03第三次制图复核公开验收完成：9bf326d08d50f16efd5d3d776b7d3f6ddf23f945已部署main；104个公开文件逐字节hash与本地一致，21页/18图、417目录/38来源、六CAD、四视口及页码来源入口通过。公开实际字体互撞、图像覆盖、墙门覆盖、楼栋覆盖及索引压墙均为0。公开三应用入口与合并后的最新main装配一致，release仍640878b。证据atlas-drafting-{public,deployment}.json、current-atlas-public.json；后续记录提交不改图册或应用字节。
