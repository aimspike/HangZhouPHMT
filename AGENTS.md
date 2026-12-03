# 项目工作指引

- 2026-12-03高质量照明：`scripts/lighting-quality-profile.json`与`bake_quality_lighting.py`是显式v2配方，建筑/家具4096、AO1024、6次漫反射、独立chart的OIDN RTLightmap，无额外高斯平滑；电脑1536/手机1024及512×256/256×128的16位反射。手机从高质量HDR逐chart面积积分并重填gutter，只下载本档；低于3072纹理上限选小图集，家具LOD独立。完整OIDN2.5.0由`setup_lightmap_denoiser.py`安装到work，隔离持久Python加载完整权重，不能在Blender进程混用同名DLL。六包完成后`finalize_quality_packages.py`保存原PNG与`external-png-v1`引用，禁止把150MB级重复Base64元数据原样提交。正常build核验配方、格式化脚本和输入hash；同模型同机位固定/自动曝光、两档请求、4px gutter/无损PNG、冷/热/失败/离线须复核。原v1 baker保留可复现基线，不恢复运行时路径追踪，不提高曝光范围来代替光照细节。

- 2026-12-03门与安装支撑：平开门保留原门洞、门扇轨迹及贴墙停车，通过三组等长双臂偏心铰链连接门框和门扇；硬件需与门扇一起做25步墙/其他门框及每门对625态检查，不能只验门体。B/C花洒整套转至西侧实墙，部件名去除`.数字`后缀后匹配；B固定玻璃在东侧，C不恢复西侧玻璃。B/C阳台镜柜由柜内落地背架承托，不增加阳台建筑墙；电视用柜面底座支撑。验证`verify-door-connections.cjs`、`verify-fixture-mounting.cjs`。这些可见几何进入完整场景，六套Cycles包均重算，原建筑snapshot/门配置/量化模型不改。

- 三维白天常亮与切时段（2026-12-03）：orbit（普通/整栋/小区）室内灯全天强制开且禁用开关；walk白天手动、夜晚强制保持。daytimeLights与强制值分离，保存/URL携带手动值，B/C不读A旧记录。明确切时段短期加速有界AE，不跳设曝光，允许漫反射就绪先测光、反射继续加载；相机运动原策略保持。原模型/烘焙不改。验证verify-orbit-lights-transition.cjs、verify-orbit-light-entry.cjs及verify-camera-motion.cjs，报告quality-report/orbit-daylight/，只推main。

- 2026-12-03接缝与调试：src/surface-ownership.js仅在绘制期间裁除可见建筑同向轴对齐共面覆盖，保留uv2/houseStaticUV，finally恢复源几何；相机移动复用缓存，不改建筑bake-source。模型调试在设置内，诊断不进曝光/反射，退出正常材质与平滑曝光；原始面只作调试对照。厨房吊轨顶盖80mm、避侧/端盖，不恢复重叠外顶面。验证verify-surface-ownership.cjs、verify-zfighting-motion.cjs、verify-debug-view.cjs。
- 2026-12-03 65C覆盖旧布局：次卧1.20m床、0.40m深柜、无床头柜，床南0.55m/床尾0.79m、柜前0.38m仍受限；沙发背南墙朝北电视、西侧小餐吧。厨房原洞口保留，默认双片约0.554m房外吊轨向南收叠，允许平开；马桶背西墙朝东，北侧整宽淋浴区，花洒安装西实墙避北窗。C毛坯/A高/手机及镜像完整Cycles重算，A/B实际scene与旧完全相同仅刷共用hash。实黑结构标记按原矩形与墙段交集，图例结构待核，不认定承重。报告quality-report/c-redesign-debug/及context/C_REDESIGN_DEBUG_20261203.md，不发布release。

- 2026-12-03默认家装与两户修正：没有显式decor且没有有效旧装修选择时，A/B/C默认家装A；decor=a/bare优先，A有效旧记录只读恢复，B/C不继承A旧设置。loader和UI共用初始选择，显式毛坯不下载家具，保存账号继续暂停。65C沙发改南墙两卧室门之间1.65m双人位，取消通道散椅/边几，电视上北墙；沙发前通道约0.918m、东侧1.08m，镜像同样。89B b-wall-09按W01第9页由低栏杆纠正为0.17m厚/2.96m高实墙，南设备平台外沿保持开放；不得恢复漏墙。B建筑/全部Cycles、C仅装修Cycles与两朝向重算，C毛坯和A室内烘焙保持。当前图册REV04同步，原件不改。验证verify-default-decor.cjs、verify-sofa-wall.cjs、verify-sofa-wall-sources.py及middle-decor；只推main。

- 2026-12-03手机横屏：楼栋/小区入口横排放在缩放工具上方，与底部工具栏至少间隔8px；横屏时段/装修/灯控/场景与缩放保留44px触控高度，左右和底部避开safe-area。室内装修快捷按钮靠右，避开左下方向键；旋屏、低可视高度与设置面板检查须使用实际坐标点击及多点命中，不能只验无横向溢出。验证`verify-mobile-landscape.cjs`；CSS调整不改模型/光照/烘焙和资源包，不发布release。

- 2026-12-02 AUD-09兼容照明：门态/材质/顶面失配仍标记非固定匹配，但保留当前装修Cycles天光/灯光间接基底，太阳用当前门段遮挡、反射从当前场景生成；不得恢复全黑的占位贴图或靠扩大曝光范围掩盖。兼容资源下载与实际分房间材质绑定分开，整组完成且当前请求仍有效才apply；加载期间保留上一套可用光照，旧请求不提交。原墙线/模型/烘焙不变。验证`verify-compatible-lighting.cjs`、`verify-compatible-transitions.cjs`、`verify-camera-motion.cjs`，对应报告`quality-report/p1-lighting-motion/`。回退是近似传输，不宣称任意改门/材质后全量重烘焙。

- 2026-12-02图册制图：遵循context/DRAWING_STANDARD.md。原图核对后采用可见提升方案图像，平面采用分层SVG/CAD；长注释置图外，验证实际字体与图像/墙/门/楼栋无覆盖。禁止恢复通用重复窗格冒充各栋立面；完整四向施工图缺件。图册重建与PDF逐页目视、来源字节、CAD审计及公开版本验证后推main，原件/三维/烘焙不变。

- 2026-12-02资源优化长期标准：后续网页、户型、家装和资源制作必须遵循`context/RESOURCE_STANDARD.md`。传输层采用显式版本、家具索引差分、选择性PNG像素无损重压缩、模型原字节传输及兼容光照按通道合包；引擎/metadata并取、模型/索引并取，相同公共代码跨户型同URL。验证真实公开编码/下载量、完整hash、冷/热/断网/失败和同机位像素，不改原模型/烘焙数值，不恢复账号设置保存。该标准覆盖下方历史单HTML限制。
- 2026-12-02楼号纠正：G01/P03仅为工程编号，不直接作为最终门牌。1号东北靠诚业南路由用户确认，2西北/3西南/4东南是BN01销售鸟瞰配准暂定，缺正式门牌对照。src/site-environment.json与当前图册按NUM-01采用；勿恢复旧1东南/2西南/3西北/4东北。各户朝向仍未核准。原图不改，问题见references/phmt/building-number-20261202/README.md。

- 2026-12-02显示家具与光照：`showFurniture`仅控制家具显隐，固定照明/AO/反射按`decorPreset`选择，隐藏家装A不能切到毛坯烘焙。固定态显隐不重组光照atlas或重载反射；门/材质/顶面变化仍按原规则回退，动态反射仍更新。房屋选择楼号/楼层/户号同排三列，桌面点击高度36px、触屏40px，房间选择保持首区。验证`verify-furniture-visibility-lighting.cjs`；纯渲染/UI不重烘焙。

- 本轮真实地址联动后A也采用同源四户外壳，环境约89k/74k（桌面/手机），B约95k/81k，C约89k/75k；新的共用外壳上限120k三角形/200对象覆盖A/B/C，替代A旧通用外壳60k限制。实测对象/几何与缺ANGLE合并回退须验；真机帧率/发热未验，不能由预算通过代称。


- 2026-12-02房号入口：房间选择仍为首区；移除可见“户型与朝向”，按src/residence-catalogue.json提供楼号/住宅楼层/户号，默认1-1801。R01/R02实读网格为四栋2—24层01—04，共368套；18层面积16样本，其他层只能标同列参考面积。1/4中间模型匹配C、2/3匹配B，01/04匹配A；模型匹配和01西/04东的地理门牌配准尚缺带号标准层，保持mappingConfirmed/orientationConfirmed=false和页面说明。仅目录catalogueConfirmed=true。三个选择更新URL与实际户型/环境高度，跨页保留装修/时段/白天灯态/模式，夜晚常亮保持；不得恢复透明结构、总层数/层高设置或存储写入。见context/RESIDENCE_CATALOGUE.md。

- 2026-12-02用户指出89B餐桌堵玄关，覆盖旧B西墙卡座：改厨房南墙1.10m双人卡座及1.10×0.65m餐桌，取消两散椅，冰箱不动；西侧轴线1.465m、南侧1.045m，2.5cm实际碰撞体连续路径最窄0.930m。B高/手机及镜像家装照明/AO/反射重算；建筑/毛坯与A/C照明保持，C只刷新共用源码hash。不要恢复堵通道的旧西墙餐区。


- 2026-12-02床头补充要求：床头必须贴实墙，不能与卧室门打开后停靠的墙面同侧。原图方向89B主卧靠东、次卧靠西；65C主卧/次卧均靠西；对应床头柜随床移动。东西镜像整体翻转。89A原主卧西、次卧东保持。实际软包背面顶点与墙面接触检查，高/手机及两朝向，须区分床头和整床包围盒；门扫掠/全房间连续通行保持。此条覆盖旧B/C卧室床头方向描述。

- 2026-12-02中间套家装A重新布置：89B西墙卡座餐区、冰箱移餐区东北、书桌贴东墙、卧室床柜重排；65C北侧卡座小餐区、东墙双人沙发与南端靠墙边几、次卧0.90m单人床及0.50m深柜、卫浴柜北收。原墙线/门洞/900mm内衬与平台不封窗保持。B/C房间门90°贴侧墙、厨房180°沿墙，入户门外开180°避厨房扫掠；外部公共走廊/邻户门缺标准层节点，实施需复核。每门25步实际定向碰撞、各门对625态、关闭射线、家具/墙和5cm网格连通验证；B餐区东1.352m/客厅1.118m、C桌沙发1.168m，C次卧南0.485m局部受限明确报告。高/手机、毛坯/A及镜像四包Cycles照明AO反射重算，建筑快照和回退图不变。A可选门参数不适用，实际bare/a/a-mobile导出逐字段与原scene完全一致，仅刷新共用源码校验hash，A照明payload保持。新资源继续按需和hash缓存。报告quality-report/middle-decor/；正式release不推进。

- 2026-12-02用户明确要求“拆分资源＋按当前需要下载＋独立缓存”，覆盖此前单HTML自包含和0同站资源请求规则。main网页采用轻量HTML＋`docs/runtime/`内容hash资源＋同站scope的`resource-sw.js`，禁止CDN/第三方运行依赖；保存账号仍暂停，只允许独立网页资源缓存。`build_house.py`校验原烘焙后由`split_resources.py`发布，A/B/C共享内容相同的引擎/贴图/模型，按当前LOD/装修/时段/镜像/房间反射加载。`--standalone`仅额外导出work/resource-build，不发布站点入口。移几何才重烘焙，传输改动不改原assets/static-bake及输入hash。验证资源完整性、冷/热/断网已访问缓存、缺缓存API/缺资源/慢网/缺扩展、真实下载字节及相同机位像素。已缓存内容可离线复用，未访问资源离线不可用；Windows WebKit离线导航模拟不当作真机通过。

- 2026-12-02用户移除“楼层与透明楼栋”：不得恢复楼栋/楼层/透明结构控件或透明线框。保留默认18层、兼容building链接的实际环境背景及整栋/小区取景，`createHouseBuildingBounds`只返回范围不生成场景对象；旧floorLevel/showBuilding不恢复，原缓存只读。房间选择为设置首区，按当前rooms除equipment生成（A10/B11/C8），包含玄关/过道，点击后相机须在对应房间内可通行处；户型/朝向独立保留。验证`verify-room-navigation.cjs`，此前交互楼层专项按已移除状态判断。

- B/C所在楼栋外壳由`building_envelope.py`从同一米制plan生成，运行时`building-envelope.js`按原图/镜像整体配准；勿恢复通用楼体中心或重复窗贴图。当前层仅省略真实单元，邻户随剖切；共墙按实际共享区间裁除，A北侧露出段保留，公共板不重叠、只沿外露边收口。公共核心/邻户拼接和楼号门牌对应仍为示意。仅环境外壳变化不改室内bake-source；验证`verify_middle_envelope_sources.py`、`verify-middle-envelope.cjs`与离线回归，实际WebGL图见`quality-report/middle-envelope/`。B/C环境预算120k三角形/200对象，不套用旧A60k上限。

每次开始新功能、修复或其他代码修改前，先使用 `$git-sync-before-feature` Skill 检查工作区，并在工作区干净、分支及 upstream 正确时执行 `git pull --ff-only`；同步成功后再修改文件。同一任务内连续编辑无需重复拉取。若 Skill 尚不可用，也必须遵循此规则；本地有改动、分支分叉或同步失败时保留现场，说明阻碍并先解决同步问题，不自动 stash、rebase、丢弃改动或强推。

先阅读 `context/HANDOFF.md`、`context/REQUIREMENTS.md` 和 `README.md`。

- `src/house.template.html` 为主模板，`src/interior.js` 管理分房间材质、门与整栋透明结构；`src/environment.js` 管理室外环境。
- `python src/build_house.py` 生成 `docs/index.html` 与同站按需hash资源，在线版无CDN/站外运行请求；`--standalone`额外导出work中的离线单HTML。依照`context/RESOURCE_STANDARD.md`验证传输与画面。
- 编辑源码后重新构建。不要只改生成的 HTML。
- 用户要求：每次修改完成后，进行对应验证，提交 Git 并推送到 GitHub。`main` 为开发分支，展示页变更需同步更新 `docs/index.html` 并检查 `https://aimspike.github.io/HangZhouPHMT/preview/main/` 测试部署；`release` 为正式发布分支，正式网址始终使用它的 `docs/` 内容。常规开发只推送 `main`，用户要求正式发布时才将已验证的 `main` 合入 `release`，不要自动将每次开发改动发布到正式版。发布流程见 `context/DEPLOYMENT.md`。
- 所有墙体必须横平竖直；照片的斜线是纸面褶皱。
- 保留微信和手机适配，设置面板默认收起、canvas 显式视口尺寸及 WebGL1 兼容。
- 修改几何或门洞后，通过浏览器 `houseBakeSource()` 导出 `src/bake-source.json`，再依次运行 `bake_lighting.py`、`bake_sun.py`、`build_house.py`。
- 保留材质 clone 的 onBeforeCompile/customProgramCacheKey，及光照 uv2。
- 用桌面和移动视口验证启动、全部烘焙纹理加载、屋顶覆盖与控制交互；模拟微信不代表真机微信已验证。
- 楼栋轮廓来自示意图，当前户型位于左端，其他户型与总层数不应描述为测绘结果。
- `.local/` 是完整本地会话备份，不得提交 Git 或发布到网站。凭据不可写入源码、日志或仓库。
- `src/decor-preset-a.js` 是独立可选家装层；原图与分类在 `references/interior/preset-a/`，实际场景截图在 `assets/interior/preset-a/`。仅调整此层家具不改变建筑烘焙快照；应验证 `houseBakeSource()` 一致、`decorDoorClearance()` 无碰撞及观景位置可移动。建筑墙线/门洞更改仍须全量重烘焙。
- 中间文件写入 `work/`。无需创建新会话或子代理。

- 当前默认夜晚；7扇入户/房间门全部默认平开。两间卧室门仅允许贴墙平开；书房、厨房、卫生间、储藏间仍可选房外单侧推拉。保留用户已有保存设置。改门位置需运行 `houseViewer.doorMotion()` 和 `doorClosure()` 检查墙、门扇与门框。
- 灯状态独立放在三维与室内主界面，设置面板仅保留灯光亮度。按2026-12-02最新要求，选择夜晚时强制开灯并常亮，开关禁用、显示“常亮”，不可关闭；选择清晨/正午/黄昏默认关灯，白天允许手动开关，切换房间/浏览模式不重置。旧夜晚关灯记录只读保留、当前显示开灯；白天已有明确灯状态只读恢复。恢复时先选保存的时段再分发控件事件，避免默认夜晚改掉旧白天关灯。测试夜晚只验常亮，白天先选时段再设灯态。

- 日光与天光各自有增益控件。`bake_sun.py`依次调用solar_bake.py和sky_bake.py；天空占用灯光贴图R通道，G/B是夜间灯具，必须保持。太阳反射和天光用sqrt编码，shader解码后参与线性照明。

- `src/plan-layout.json` 是图纸与网页墙线、门洞、门配置和原图实黑标记的共同来源；修改门洞必须同步重绘和重烘焙。承重标记仅根据原图实黑区域，不可自动把厚墙全部标为承重。

- `settings-storage.js`为本地/可选Supabase云同步；配置为空不得发云请求。公开配置在`cloud-config.json`，部署SQL/说明在`cloud/`。会话令牌不得导出或提交。
- 2026-11-26用户因易用性不足暂停“保存与账号同步”，转待办T06。main通过`enabled:false`暂停写入、导入导出、登录/云请求和后台同步；已有本地设置只读恢复、数据不删。面板不显示该入口，当前调整仅本次浏览生效。未获重新实施要求前不要自动恢复；涉及保存的历史验证须按暂停状态判断。
- `wall_junctions.py`为网页与矢量图共享的11处直角补片。当前烘焙快照134mesh/roof131/219图（89A客厅按指定专题册第12页立面纠正分格）；变几何才重烘焙，纯渲染改动不需要。客厅为宽幅通高玻璃＋窄列上下分格，900mm横框仅在北端窄列，按用户2026-12-01最新要求拆除客厅窗下墙/内衬墙和窗台，窗顶按立面比例约2.20m，下框嵌入至顶面与地板0.0015m齐平，新增窗边地板延至框内沿；当前西边套为PDF东边套镜像。生活阳台/南北设备平台暂不封窗，不采用2026未来封窗选项。

- V12.1按用户要求移除运行时路径追踪、入口及CPU/GPU脚本，保留实时烘焙照明与V12其他改动。替代方案见`context/LIGHTING_OPTIONS.md`；未获新实施要求时仅作评估。

- 项目目录以用户当前指定的工作区和 `git rev-parse --show-toplevel` 为准；当前克隆为 `C:/PHMT`，历史记录中的 `D:/HangZhouPHMT` 不应覆盖当前工作区。GitHub为`aimspike/HangZhouPHMT`，展示地址`https://aimspike.github.io/HangZhouPHMT/`。

- 装修方案仅有毛坯（无家具、水泥基底）和A；客厅电视在北侧、沙发在南侧，保留书房推拉门停车空间。主卧床头朝西贴墙，次卧床头贴东墙。阳台东西两侧均为全高实墙，西侧与邻居相连，不能按围栏剖切。衣柜背面与床头应贴墙，卧室门扫掠与床其余三边通行必须验证。
- 装修方案面板仅保留切换与说明；已移除参考图相册、保存效果图快捷按钮与观景位置选择，不再内嵌参考预览。仓库原图保留，通用相机和原有房间选择保留；`captureView`仅用于自动检查/导出截图。

- V14的`src/render-quality.js`提供分房间场景反射/PMREM与深度接触遮蔽，仍为WebGL1实时渲染，没有恢复路径追踪。天空半径420m，反射相机far必须覆盖天空；透明混合不能写RGBE目标，优先linear half-float，缺扩展回退linear RGBA8。烘焙漫反射与环境反射避免重复累加。纯渲染变化不改bake快照。
- A方案：阳台洗烘柜贴东墙，正面西；储物间北/东/南三墙U形六层架，18mm板、24mm柱，高2.46m、深0.23/0.26/0.23m。北架避西门扫掠，中央净宽约0.655m。不得通过移动原墙/门来容纳家具。
- 画质auto/high/balanced/light纳入现有设置保存；桌面auto精细、触屏/微信auto均衡。运行`validation/verify-render-quality.cjs`验证HDR/depth扩展缺失回退及昼夜切换。截图来自真实WebGL画布，不能称照片级或真机验证。

- V16.2 已将 feature/render-quality 的家具/PBR/接缝修复合入 main，后续在 C:/PHMT 的 main 开发。保留主干阳台屋顶、顶灯；当前窗边地坪修复后为219张建筑回退烘焙；效果报告随 main 更新，feature 仅作历史评审快照。模型资产修改后运行 verify-rebuild-topology.cjs；不得把旧 feature 烘焙覆盖主干。

- 层高按2026-12-01用户要求固定为3.00m项目模型值，现有资料未直接标注标准层高；净高2.80m须另列，不混称层高。移除层高滑块，历史storeyHeight不用于当前渲染，原记录不改写；楼层选择与既有其他设置只读恢复保持。

- 2026-12-01用户改为自适应曝光，覆盖此前固定曝光要求；2026-12-02扩至三维俯瞰。`src/auto-exposure.js`按实际画面中间调平滑测光，等烘焙/反射稳定后参与；普通三维按当前户型的屏幕投影范围测光，整栋/小区按全景测光。三维复用现有室内烘焙，不等待室内反射probe；二维仍固定曝光。不得在灯开关、房间切换、三维/室内互切或鼠标松开事件中跳设曝光。四时段旧值只作室内初始值。固定烘焙现在按433个面单独排图、4px gutter及texel中心UV，保留原uv2供回退；修改映射需同步离线/运行时并检查`verify-lightmap-charts.py`。

- 2026-12-01楼栋默认按用户要求为1栋1801，可选1—4栋。楼栋总层数由`building-profile.json`逐栋固定并与室外楼体共用，不恢复总层数/层高控件或来源/历史越界提示。旧totalFloors/storeyHeight忽略，旧floorLevel限制到所选楼栋有效范围（覆盖原超24层兼容规则）；原缓存数据只读保留。

- A东西镜像按root x翻转，世界太阳不翻转。B/C独立数据在src/apartments/{b,c}，家具在apartment-decor.js；build_house.py同时生成docs/apartments/b、c自包含页面，不能用A缩放冒充。B/C用export_apartment_sources.cjs导建筑、export_static_bake_scene.cjs的STATIC_OUTPUT隔离导全场景，bake_apartment_lighting.py依次灯/太阳/天光及镜像太阳，bake_apartment_cycles.py按APARTMENT_FAMILY及APARTMENT_EAST生成独立包。B/C原方案内衬墙保留，平台未来封窗不采用；楼内位置/门牌未经确认只作示意，不覆盖A西1栋1801。
