# 发布信息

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

## 部署与公开验收记录

## 清缓存首开与三维黑面（2026-12-08，仅main）

功能1f900bf，合入同期CAD图册和公开记录后868212c经[Actions48015903158](https://github.com/aimspike/HangZhouPHMT/actions/runs/48015903158)成功部署。默认家装A三维、当前状态照明就绪后出图、逐块进度与无数据超时、16位无损分平面及默认夜晚原值合成；三维剖切重映射/低照度补光/房间反射，室内恢复原采样。原模型及烘焙不改，本轮不称拆墙完整重烘焙。

公开三入口按Pages隔离、worker/inventory一致；1091变更runtime346917472解码字节实际全hash，984未变记录继承既有全量公开证明；报告18文件+2索引全hash。A/C触控两镜像昼夜8状态/旋转松手/室内恢复/装修兼容/小区往返及报告四宽32比较切换通过。公网冷开独立记录A正文7104460→5070267B（-28.63%）、C6196171→4468116B（-27.89%）；本地固定限速与公网数据分列，均不代称实体手机流量速度。见[对比报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/cold-start-cutaway/)、[详细记录](COLD_START_CUTAWAY_20261208.md)及validation/cold-start-deployment.json。release远程/公开元数据6577d20及正式首页原字节保持；后续证据提交不改已验应用、资源、报告或图册。

## 综合图册CAD修正（2026-12-08，仅main）

实现6e34ed5302ce619879ca7bd89789a99f146e81f4经[Actions48013105078](https://github.com/aimspike/HangZhouPHMT/actions/runs/48013105078)成功部署。[main综合图册](https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/)更新为REV.06：25页PDF、22张SVG/PNG、10份DXF，六户型及四标准层复用标准CAD原线位，门窗定位按22个源块符号核对。W01窗改与未标版次CAD分列。

公开120资源下载/hash、1280/390/320/740四宽、25打印页、22图排版及41短来源通过；用户指定的正式标准层入口11源件与采用源全hash相同。三应用shell按Pages转换、worker/inventory一致，未重复验收全部runtime。release远程与公开元数据仍6577d208097488471f7cd6757caae089d1525704，正式图册仍REV.05且index/manifest与release相同。证据validation/atlas-cad-20261208-{deployment,browser-public,drafting-public}.json；详细边界见[CAD采用记录](ATLAS_CAD_ADOPTION_20261208.md)。后续记录提交不改已验图册、三维或正式分支。

## v1.2 清理、跑测与发布（2026-12-08）

用户授权清理和简单跑测，无异常正式发布。本轮以3bac83f应用/第三版媒体为基线，先备份并逐文件校验，删除1954个无现用/发布引用的runtime旧副本357275980B；现用2063项426050882B、入口/worker/inventory、src/assets均保持。重建、资源/40模型、Pages11项和零候选dry-run通过；三户型桌面/手机6页及12画面、三模式/昼夜/门态/装修/C镜像、C手机冷热/已访问离线及媒体四宽108跳转通过。本轮不会把既有全组合、耐久或隐私审核计为重新执行。main验证后按流程快进release，公开结果完成后另补。版本记录[RELEASE_V1_2.md](RELEASE_V1_2.md)；清理与跑测[报告](https://aimspike.github.io/HangZhouPHMT/quality-report/release-v1-2-20261208/)。

## 多机位室内宣传（2026-12-08，第三版）

素材8862cdb、整合远端隐私记录的8fc710e及字幕缓存修订126033f已部署。60秒13镜头，9个新拍室内机位/1.35倍画面节奏，六类家装房间和10秒毛坯三机位；独立天光宣传项删除，配音/字幕/六宫格同步，正式网址二维码保持。公开1280/390/320/740四宽有声播放、各27处跳转共108及视频/SRT/VTT/封面/海报/入口6文件全SHA256通过，无天光宣传/分支字样，图片与已解码正式网址二维码成品一致。

三应用入口按Pages转换、worker/inventory与原应用保持；未重复验收全部runtime。release远程/公开元数据仍640878b，正式首页42107618字节及SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`保持。见[素材与独立证据](../assets/promo/main-20261208/README.md)。后续记录不改已验视频、图片、字幕或应用。

## 各分支隐私复审报告（2026-12-08）

最终报告317e653由[Actions47985934660](https://github.com/aimspike/HangZhouPHMT/actions/runs/47985934660)成功部署。报告/索引4文件全SHA256、1440/390/320/740四宽8状态、证据JSON和链接通过，零页面错误、横溢出与自动站外请求。三应用shell按Pages转换、inventory/worker与当前Git一致；正式release引用和公开元数据仍640878b，正式首页继承本轮9de14c6已实际下载的42107618B及hash证据，未重复验收全部runtime。证据[privacy-review-20261208-public.json](../validation/privacy-review-20261208-public.json)。

邮箱定向清理仅更新main历史的6次提交身份，21个编号变化，所有树/消息/姓名/日期/拓扑保持；其他分支/标签不变。内容审核随后补扫并行宣传更新，最终固定快照126033f为212提交/14758文件内容对象，6173个OCR输入全完成。旧合同原照HEAD仍200，6个旧邮箱提交对象均确认仍可返回原地址，Support申请仅私有准备、未发送，不能称彻底删除。后续证据提交不改变已验报告、应用、图纸或媒体字节。

## 宣传文案与二维码修订（2026-12-08，第二版）

第二版素材提交3b599ab已公开部署，视频/海报/封面和宣传页去掉分支字眼；两张二维码实际编码为正式根网址，主要开始看房入口同步。公开元数据/manifest一致，四宽有声播放、每宽21次跳转及6文件全SHA256通过，线上图片字节与已实际解码的成品一致。原AAC音轨与第一版逐字节相同。见[第二版文案与二维码验证](../assets/promo/main-20261208/branding-public-validation.json)。

三应用入口按Pages转换、worker/inventory与本地保持，未重验全部runtime；release远程/公开元数据仍640878b，正式首页42107618字节和SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`保持。本轮仅修订宣传，不自动发布应用。后续记录提交不改变已验媒体与应用。

## 主干宣传素材更新（2026-12-08，正式版保持）

素材提交1acd352经[Actions47973179371](https://github.com/aimspike/HangZhouPHMT/actions/runs/47973179371)部署成功，90c58de字幕清单换行修正后公开元数据/manifest一致。主干[promo预览](https://aimspike.github.io/HangZhouPHMT/preview/main/promo/)采用60秒中文配音视频、六宫格和封面，覆盖当前三户型与最新65C。公开四宽有声播放、各21次跳转及6文件全SHA256通过；三应用入口按Pages隔离转换、worker/inventory与本地一致，未重复下载全部运行资源。

release仍640878b，正式首页42107618字节/SHA256 `3e0c591f57b606c3a6b1fdf3f1a02bcc51bc4ca4181fe16c9b6c67a3ac114421`保持。未正式发布、建tag或GitHub Release。素材来源、分镜和独立验证见[交付说明](../assets/promo/main-20261208/README.md)，后续证据提交不改已验媒体/应用。

## 发布前校验（2026-12-08，正式版保持）

当前应用候选52ba4a7，干净main pull --ff-only后重建零产物差异；Pages11项、2063本地资源及当前公开全量运行资源hash通过，共426050882解码字节。三入口按Pages转换、worker/inventory一致，新/旧图册146项实际全hash；正式首页与release字节一致，release仍640878b且为候选祖先。65C168请求组合/76画布、15profile、柜门/通路、手机检测、30尺寸组、冷热/离线/故障和图册四宽复核见[校验记录](RELEASE_CHECK_2026-12-08.md)。本轮仅修验证工具和报告，不改应用，不执行正式发布。REL-01素材版本与AUD-12/真机/资料边界继续保留。

报告b5fe761经Actions47962923520成功部署main；127内容文件全SHA256、1440/390/320/740四宽筛选/翻页/图片及报告索引通过，零页面错误。部署后三应用入口、worker/inventory再次与固定候选52ba4a7一致，Git远程和正式根站release仍640878b。证据validation/release-check-20261208-{public,deployment}.json。后续证据提交不改已验应用/报告/图册/媒体。

## AUD-12 次卧与手机模拟验收（2026-12-07，仅main）

功能4f64afe，合并远端CAD资料后最终0e6a606由[Actions47806713084](https://github.com/aimspike/HangZhouPHMT/actions/runs/47806713084)成功部署。公开三应用入口按Pages隔离转换、worker/inventory一致；169变更runtime资源65,633,184字节与报告36文件68,409,994字节实际全hash匹配，1894未变资源清单继承已验基线。公开C桌面/触控两镜像4布局、报告四宽32对比/示意切换和A/B/C检测页采样/旋转/恢复通过。三档Windows手机模拟连续10分钟结果单列，不代称实体发热或真实微信验收。详[AUD-12收尾](AUD12_CLOSEOUT_20261207.md)与[公开报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/aud12-closeout/)。release Git与公开元数据仍640878b，后续记录提交不改已验应用、烘焙和报告。

按时间倒序，记录 2026-12-01 及之后的部署。更早的记录见 [archive/DEPLOYMENT_2026-11.md](archive/DEPLOYMENT_2026-11.md)。

## 文档整理与报告索引（2026-12-04，仅文档/展示层）

四次提交推送main：`87bf2ed` P0 事实错误、`ea1376d` 报告索引与入口标题、`1e20072` 文档结构拆分、`24d7077` 体积清单，`4cfca49` 补 DEVELOPMENT 链接。本轮不改模型、烘焙与应用逻辑，release 仍为 `640878b81259a5eceeb9f7caa5a9b27c6b33ae07`。

应用字节仅因入口标题缩短而变：三个 shell 各减 17 字节（a 186807→186790、b 152658→152641、c 150320），与标题字节差一致。`verify_resource_packages.py --content-only` 仍为 2063 项 426,166,916 字节、40 模型 LOD；`test_pages_assembly.py` 11 项通过；155 个文档相对链接零失效。

`docs/quality-report/index.html` 由 11-25 的资产重建报告改为 37 份报告的索引，原报告移至 `rebuild-20261125.html`；引用该路径的 `context/DEVELOPMENT.md` 已同步。`validation/` 下既有证据未改动——`verify_resource_packages.py` 写入的 `middle-decor-resource-packages.json` 已复原。

GitHub 仓库首页取默认分支 `release` 的 `.github/README.md`，本轮新版在 main，须等正式发布合入后才会在首页生效。

## 发布前审核与准备（2026-12-04，不推进release）

公开验收已完成：报告提交b6284d5经Actions47247630357成功部署，438内容文件全hash及1440/390/320/740四宽筛选、翻页、海报和36秒视频播放/每宽7点跳转通过，零页面错误。公开三应用入口按Pages隔离转换与冻结候选44158a6一致，worker/inventory保持；Git远程及正式站release仍640878b。证据validation/release-review-20261204-{public,deployment}.json。后续验收记录提交不改应用、报告或媒体字节。

固定应用候选44158a6，相关会话已完成；本轮独立576请求组合/388稳定画布、84布局、6调试组、14缓存/故障、公开6页/12状态、scope与当前图册104资源通过。2063本地资源hash与最终任务同字节公开全量证明一致，11项Pages装配通过。新增审核报告、新六宫格与36秒无声展示草稿及版本说明；本轮只更新main文档/报告/媒体，不改应用，不建tag或GitHub Release，release仍640878b。AUD-12柜前0.38m限制、真机验收与素材采用/正式指令继续保留。详见[审核记录](RELEASE_REVIEW_2026-12-04.md)、[版本说明草案](RELEASE_NOTES_DRAFT_2026-12-04.md)及[在线报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-review-20261204/)。

## 三维常亮与时段过渡（2026-12-03，main公开验收通过）

2026-12-03按用户新要求：普通三维/整栋/小区总览的室内灯全天强制常亮，覆盖旧白天默认关灯规则；室内漫游白天仍默认关、允许手动，夜晚常亮。daytimeLights单独保存本次手动选择，三维强制值不覆盖它；模式往返、旧设置只读和URL/cross-family灯态按此分离，账号设置写入继续暂停。

切时段调用autoExposure.beginTimeTransition，当前漫反射烘焙就绪即可参与测光，不等待反射完成；反射继续按原规则加载。短期稳定等待60ms/采样100ms、提亮1.15EV/s/压暗1.35EV/s、时间常数0.35s，最长4秒后回普通速度。整个过程不跳设曝光，不更改曝光范围；普通相机运动仍原250ms/450ms/0.42及0.65EV/s策略。几何、UV、照明/AO/反射资产和所有原烘焙input hash保持，无需重烘焙。

本地三户型×PC/手机/WebKit/缺扩展12组合共96时段状态，逐帧最大曝光步0.0675EV（50ms上限），B20实际鼠标/松手/平移仍通过；旧设置/URL24组合及跨户型灯态通过。相同灯控规则下单独对比旧/新曝光：B桌面夜→正午进入稳定值±0.12EV的时间，三维3.90→1.63s，室内5.47→1.87s；手机三维3.84→1.51s，室内5.28→1.85s。每次计时含当次加载/解码，不代表固定网络或真机性能。详见quality-report/orbit-daylight/及validation/orbit-lights-transition.json/gzip；报告图区分真实旧网页关灯vs新常亮画面、以及相同常亮规则下仅换AE实现的曲线。main开发，不发布release。

功能8137572b95f34d8dfc5271cbf28d960997a497e2已部署main并公开验收。三套入口、worker/inventory按Pages隔离转换匹配；唯一变更common全SHA256核对，实际gzip 97,501字节，1542未变资源继承25605ec公开基线。B桌面/手机16个时段状态逐帧、三户型旧记录/URL24组合及跨户型手动灯态、手机冷/热/已访问离线通过。报告6文件/四宽64选择、2条实际曝光曲线和全部画面解码通过。0页面错误/站外依赖/设置写入；release Git与公开元数据仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。后续验收记录提交不改已验网页/图片/runtime字节。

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


---

2026-11-26 及更早的部署记录见 [archive/DEPLOYMENT_2026-11.md](archive/DEPLOYMENT_2026-11.md)。

### v1.2正式站验收结果

首发2230622流程成功但公网仍旧版，独立54593b4同步main/release重部署后根站与main元数据一致，Actions47991221041通过。三入口/worker/inventory及媒体/页面字节、74运行资源样本、旧资源3项404通过；三户型电脑/手机6页12画面、正式媒体四宽108跳转、报告24文件四宽、root/main scope与设置隔离均通过。源应用、现用2063资源与最新第三版媒体保持；本轮仅清除1954旧副本。最终记录提交不改已验应用/媒体，标签与Release随后创建。详RELEASE_V1_2.md。
