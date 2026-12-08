# 续接上下文 · 当前实现

## 清缓存首开与三维黑面（2026-12-08）

用户反馈手机流量首次加载慢、默认要家装A三维、稳定三维多处黑面。干净main同步6577d20后只改传输/渲染/入口；默认A不再被旧毛坯记录覆盖，明确decor/mode链接仍优先，旧数据只读且T06不恢复。45秒总超时改连续无数据超时，逐块进度，照明/纹理/反射就绪才显示canvas。16位RGB高低字节分平面PNG（rgb16-planes-v1），默认夜晚预合成initial-night-v1，AO独立RGB避免alpha预乘；1090图逆置换和三户型两档6组GPU图集/家具Float32输出与原合成完全一致。原模型、墙门、建筑快照、原烘焙保持，v2配方不变。

剖切缩短墙体后重映射实际高度，暴露墙顶取两侧照明近似；接近零照度的暴露暗面加低强度当前天光/灯光，三维各房间按帧采线性反射。进入室内恢复原UV/补光关闭/反射失效后走原静态房间反射；小区/整栋不加这层剖切补光，曝光范围不扩。该展示近似不称拆墙后完整烘焙。详[COLD_START_CUTAWAY_20261208](COLD_START_CUTAWAY_20261208.md)。12组桌面/触控/WebKit/缺扩展回归、6组默认/旧记录、缺包/损坏包提示、缓存/已访问离线等独立证据及8组实际画布比较随报告，限速不能代称实体手机流量速度。公开部署后另记，本轮仅main。

1f900bf与远端CAD及验收记录整合为868212c，经Actions48015903158成功部署main。公开三shell/worker/inventory、1091变更运行资源346917472B及报告/索引20文件实际全hash通过；984未变清单继承既有全量公开证据。A/C触控2组8三维态与模式往返/旋转/兼容照明，报告四宽32次切换通过。公网独立冷开正文A7104460→5070267B、C6196171→4468116B；不拿未限速公网耗时作真机结论。release远程/公开元数据6577d20及正式首页原字节保持。见validation/cold-start-{public-assets,public-wire,deployment}.json等；后续记录不改应用/报告/图册，勿重烘焙或推进release。

## 综合图册改采标准层CAD（2026-12-08，REV.06）

按用户本轮要求，干净图册工作副本ff-only同步6577d20，保留主工作区另一项渲染优化现场。build_current_atlas通过atlas_cad_basis复用标准层CAD图册十张完整plan子树，六户型替换旧模型近似图并补四标准层；25页/22SVG+PNG/10DXF，465资料/41短来源。A/B/C门窗页从实际CAD块读取22个外窗/外门符号及跨度，右侧同源索引；竖向缺件用断开定位带，不虚定窗高、窗台、分格或图向。W01窗改/既有项目修订单列，未合并到未标版次CAD；原图楼号/最终门牌对应待核，1号东北锚点保持。仅二维图册，不动模型/运行资源/烘焙/release。

DXF从公开清理源文档保留楼层依赖，不用Importer重建以免遗漏尺寸匿名块/属性字体。六户型以XCLIP裁剪，底层保留整层上下文，查看器不支持时用SVG；四整层不裁剪。原DWG继续私有。逐完整标签核对展开几何/文字、十个CAD图形子树和22符号；本地及公开验证均已完成，见下。

本地最终验证：十个CAD图形子树与源册逐项相同，十DXF完整规范化几何/文字/尺寸依赖及六裁剪边界一致，审计0错0修复；22SVG字体互撞/图像覆盖/墙门压字/越框均0，四宽/25打印页/41来源与页码通过。25PDF页全部渲染目视，118hash资源/119ZIP成员及465资料目录完整，Pages11项通过。scope复核原CAD/公示/三维运行资源未改，新DXF无私有模板值或个人邮箱。详context/ATLAS_CAD_ADOPTION_20261208.md及validation/atlas-cad-20261208-*.json。

实现6e34ed5经Actions48013105078成功部署main，公开120资源下载/hash、四宽/25页/22图/41短来源及字体碰撞检查通过，原正式标准层11源件全hash匹配。三应用shell按Pages转换、worker/inventory保持，未重验全量runtime。release远程与公开元数据仍6577d20、正式图册仍REV.05且index/manifest匹配；main图册REV.06审核入口为https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/。后续仅验收记录，不改已验图册或应用。

## v1.2清理与正式发布（2026-12-08，本轮）

2230622已通过main线上文件/报告/资源74样本、旧资源404和C手机复核，release已快进到该SHA。Actions47990174384/Pages API成功、release检出正确，但根站仍旧640878b且release.json/新视频404，因此暂未建tag/Release，不称完成。保留证据后以新独立提交同步main/release重部署，再验实际根站。组合artifact2435990832B触发1GB告警，docs约1.28GB，不等于首开。本轮本地功能/效果全部通过，应用/媒体均未改。

用户明确授权：发布前数据清理，简单功能/效果跑测无异常后正式发布。干净main经git-sync-before-feature同步到3bac83f；后续在本任务连续编辑无需再拉取。scripts/prune_runtime.py以inventory全hash和发布HTML/JS/CSS/SVG实际引用为界，先独立ZIP备份并逐文件校验后移除1954旧runtime文件357275980B。剩2063项426050882B；重建/资源契约/40模型/Pages11项/零候选dry-run通过，当前三shell/worker/inventory、src/assets全保持。原资料、历史报告、媒体旧链接、Git历史均未清理；别从旧私有历史备份推回已撤回内容。

版本沿用v1.0/v1.1为v1.2。最新第三版媒体已具备，宣传链接改用正式根站；main测试入口独立保持。发布前先main部署与简单跑测，之后快进release及正式根站验收，最终记录另补。无新增真机声称；AUD-12/近似间接光/资料配准边界及隐私后台旧对象待处理保持。工作证据与本地恢复ZIP在work/release-v1.2-20261208，公开报告quality-report/release-v1-2-20261208，详context/RELEASE_V1_2.md。

## 去掉天光宣传项与多机位室内漫游（2026-12-08，第三版）

用户连续要求：宣传去掉“看天光”项，视频室内速度快些、尽量多机位看清多个房间。干净main pull至39bff86后，只改宣传素材与文档；不修改应用/模型/光照，不推进release。保留60秒、柔和Xiaoxiao女声/原创音乐、10秒毛坯、无分支字样与正式根网址二维码。

重新拍摄家装客厅/厨房/主卧/卫生间/书房/次卧6类及毛坯客厅/书房/主卧，共9机位，室内按1.35x剪辑，人声原速。13镜头七章7/6/16/10/8/7/6秒，原采光章节删除，六宫格第四卡改卧室书房；字幕/旁白按房间重新合成。原总览、平面、装修比较与图册复用同应用的既有原始录制，记录区分来源。新录屏使用390×844/DSF2，无截图并发；纯色预录标记仅定位实际编码剪入帧，不进入成品；海报另用桌面会话截图，保持真实WebGL。工作目录work/promo-main-20261208-r3，成品路径保持原assets/promo/main-20261208与docs/promo，新下载链接v=3。验证与部署后补记。

最终机位使用现有FOV110°，卫生间降低眼高并转向淋浴/马桶，未注入相机或改源码。录制13镜头按预录标记实际帧定位，1800帧解码及单帧候选检查通过、0标记帧；39关键帧和12切点目视复核，无加载画面，六类家装/三毛坯明确可见。11段原速女声/16条字幕匹配，4宽本地与公开有声播放、每宽27跳转共108及6文件hash通过。8862cdb素材与8fc710e远端隐私记录整合、126033f字幕缓存修订已公开；三shell/worker/inventory及正式根页保持，release仍640878b。证据在素材目录public-validation、branding-public-validation及deployment-validation；后续记录不改媒体/应用。

## 各分支隐私复审（2026-12-08）

报告317e653经Actions47985934660成功部署，公开报告/索引4文件全hash、四宽8状态及212提交/6173 OCR证据数值/链接通过。三应用shell按Pages转换、inventory/worker一致；正式release仍640878b，正式首页沿用本轮9de14c6已实际下载的42107618B/hash证据，装配源码/引用/元数据未变，未重复下载全runtime。10视频容器元数据及11783历史变更路径补查无候选/禁止路径。validation/privacy-review-20261208-public.json留证，后续记录提交不改已验报告/应用/图纸/媒体；Support申请仍未发送，后台残留未清除。

本轮覆盖3远程分支/2标签、5本地分支；最终快照126033f为212可达提交（含此前2次报告提交）、14758唯一文件对象。初始14705对象全量扫描后，补扫7文本，再覆盖并行宣传3提交及报告增量46对象（36文本/9图/1视频）。图片/PDF与视频6173个OCR输入全完成（视频10版本/0.5秒/1012帧），新增129输入0候选，20原候选图页及新9图/视频接触表目视；36PDF/465页、25DXF、32Blend及包内/嵌入/元数据复核未确认新增文件个人字段。35已撤回指纹不可达，29旧分支标签/网站入口404，赞赏付款码hash保持。

新发现main的6次历史提交个人邮箱，独立私有历史备份后定向替换为现有GitHub noreply身份，仅原子更新main；21个提交编号变化，所有树/消息/姓名/日期/拓扑保持。邮箱清理后6a662264，最终补扫快照126033f；release640878b、feature及2标签未变；本地main/task引用已安全同步，原有宣传编辑保留，仓库本地user.email设为隐私邮箱。不要从旧克隆或私有备份推回旧历史。原照旧SHA HEAD仍200；旧邮箱6接口均确认仍可返回原地址（1个首次403，经既有认证重试200）。私有Support申请已补齐但未发送，不能称彻底删除。报告context/PRIVACY_REVIEW_20261208.md及quality-report/privacy-review-20261208，公开证据不含原值/旧敏感直链；本轮不改应用/图纸/烘焙或正式分支。

## 宣传去分支字样与二维码正式入口（2026-12-08，第二版）

用户要求对外宣传去掉“主干”等项目分支字眼，二维码指向发布网址。干净main同步dd0fe70后，七章视频页眉、六宫格/封面改为“看房实录”，二维码旁为“扫码开始看房”，实际编码均为https://aimspike.github.io/HangZhouPHMT/。宣传页/仓库首页主要开始看房链接也指向该正式网址；保留资料/更多户型等有效功能链接，显示文案不暴露分支名称。在线体验以已上线内容为准，不把尚未正式发布的三户型说明为根站已上线。

使用相同原始录屏和场景，只重排标题/二维码，不改应用、模型、曝光或烘焙。AAC原音轨直接复制，配音、音乐和字幕保持；二维码从成品PNG/JPEG实际解码，七章/海报/封面HTML与宣传页可见文字检查无分支词。新下载引用加v=2以刷新旧缓存。素材路径保持assets/promo/main-20261208与docs/promo，旧第一版字节和证据可在dd0fe70追溯。公开验证完成后补记；不推进release。

第二版3b599ab已公开部署，元数据与新manifest一致；1280/390/320/740四宽有声播放、每宽21处跳转及6文件全hash通过。公开页面无分支词，三处主要看房入口均为正式网址；海报/封面公网SHA与实际解码为正式根网址的成品一致。三应用shell按Pages转换、worker/inventory保持，release远程/公开元数据仍640878b，正式首页42107618字节保持。证据branding-public-validation.json、public-validation.json和deployment-validation.json。后续证据提交不改第二版媒体、应用或正式分支。

## 主干宣传素材重新设计（2026-12-08）

用户要求按更新后的主干重新设计宣传素材。干净main同步到79fab56，以当前三入口/资源清单原字节hash固定来源；应用与12-08审核候选一致。本轮仅更新媒体/展示和文档，不改源码、模型、烘焙、曝光或正式release。新素材assets/promo/main-20261208，成品副本docs/promo；main仓库首页指向/preview/main/promo/，旧素材保留。

新主题“先逛一遍，再想怎么住”，60秒1080×1920/30fps视频配柔和Xiaoxiao普通话女声、逐词对齐字幕与低音量原创器乐，七章8/7/8/10/10/9/8秒。89A房屋选择/近景总览、89B三维/完整平面、最新65C次卧、89A完整10秒0家具毛坯室内路线、同阳台向外的正午/黄昏/夜晚、89B毛坯/家装比较、当前图册分享。昼夜同机位白天关灯/夜间常亮，不沿用旧强制关灯。装修比较剪去异步加载等待，两个真实稳定状态0.25秒叠化，末尾约0.55秒静帧；原速使用。1800×2400六宫格改用大场景，1080×1920封面和二维码均指向主干预览。

Chrome390×844 CSS/DSF2，画布780×1688、原视频390×844；录制期间零截图，海报桌面1280×900独立会话通过现有截图接口导出。只裁空白和排版，不重绘/补光。无实体手机/真机微信验收，AUD-12空间/容量及保存暂停保持。新CAD图册未采用待审核内容，仅展示既有当前图册。视频1800帧解码与单帧异常候选扫描，关键帧/19–20秒/全部章间切点目视复核；四宽有声播放和每宽21处跳转、排版/新文件hash及Pages11项装配验证。详细规格、来源、分镜和证据在素材README；公开验收完成后另记。

素材1acd352经Actions47973179371成功部署，90c58de将字幕清单按Git/Pages的LF字节核对，公开deployment.json/manifest一致。公开1280/390/320/740四宽有声播放、每宽21跳转和视频/SRT/VTT/封面/海报/入口6文件全hash通过，三应用shell按Pages转换及worker/inventory一致；未重复验收全部运行资源。release远程和公开元数据仍640878b，正式首页42107618B逐字节保持3e0c591f…。证据在素材目录public-validation.json与deployment-validation.json。后续记录和SRT/VTT显式LF属性不改已验媒体、应用或正式分支。

## 发布前校验（2026-12-08，未发布）

干净main同步后固定应用52ba4a7；重建无产物差异。当前2063运行资源426050882B与146图册文件实际全量公开hash通过，三shell/worker/inventory和正式release首页一致。新增65C两设备168请求组合/76画布、4组柜门/通路、15profile/60昼夜态、A/B/C检测入口、30尺寸环境组、14冷热/离线/故障场景及当前图册四宽通过。12-07三档10分钟只沿用为历史，不并入本轮。详情[本轮校验](RELEASE_CHECK_2026-12-08.md)。

验证工具修正：光照默认查当前包，--baseline-root显式作同几何对照；旧C对照仍拒绝。profile仅walk等待室内probe，orbit遵循既有不等待规则。首次WebKit C/图册图片等待超时、独立诊断与完整重测均留证，不直接断言超时根因。应用/模型/烘焙无改动。REL-01宣传素材旧于最终候选需采用新版，AUD-12床侧0.55m/容量取舍与真机边界保留；runtime1954未引用文件357275980B只记录未清理。新报告release-review-20261208纳入自动索引；release仍640878b，不建tag。

报告b5fe761经Actions47962923520部署成功；127内容文件全hash、1440/390/320/740四宽三类筛选/翻页/图片及索引最新入口公开验收通过，零页面错误。三入口/worker/inventory仍与候选52ba4a7一致，Git远程及正式站release640878b保持。validation/release-check-20261208-{public,deployment}.json留证；后续记录提交不改变已验应用、报告、图册或媒体。本轮校验完成，发布条件保留。

## AUD-12次卧与手机模拟验收（2026-12-07）

65C家装A次卧保留1.20m床与原墙/门，衣柜改西北角0.76×0.58×2.40m、柜门朝东，床北约0.78m、开柜后独立操作区约0.65×0.76m；床南约0.55m、床尾至墙0.79m/计入停靠门硬件约0.60m。柜宽和容量减少明确写入方案，AUD-12保持“已改善，保留空间与容量限制”。详见[AUD-12收尾](AUD12_CLOSEOUT_20261207.md)。C两朝向v2重算，原建筑快照/毛坯场景与贴图保持；B三套完整导出逐字段一致，仅刷新共有家具源码依赖hash，未伪称B重烘焙。

`?verify=mobile`修复219写死及固定按需0/0误判，等当前layout/time、反射真正ready；新增无上传、无设置写入的持续采样/横竖屏/控件/上下文恢复和人工温度/内存字段，收起浮条移到底部中央避免挡缩放。用户明确要求用手机模拟器检查，当前采用iPhone13/Windows WebKit、Pixel7/Chrome及微信UA。实体设备温度/进程内存/真实微信内核仍待验；流程见[手机验收指南](MOBILE_RELEASE_ACCEPTANCE.md)。最终验证和公开部署证据完成后另记；历史计数不叠加，release保持640878b。

最终验证与公开验收：16组B/C布局及160固定照明状态、C4组柜门逐部件/使用区/连续路线、C4组独立房门硬件、3组资源缓存与图集排图通过。三档手机模拟各连续606.5/605.1/604.0秒、588/601/600采样点，恢复出图；观察中位FPS18.9/30/30为Windows模拟，不作实体性能。前后8组画布同机位同曝光，新报告四宽32组合通过。0e6a606经Actions47806713084成功部署；公开三入口/worker/inventory、169变更runtime资源65,633,184字节与报告36文件68,409,994字节全hash匹配，1894未变资源清单继承既有基线；公开C4布局及A/B/C检测页采样/恢复、报告四宽通过。详AUD12_CLOSEOUT_20261207.md与validation/aud12-*.json；release仍640878b。合并远端CAD两提交仅共同文档冲突，保留两方记录；一次需求文档冲突标记漏清已0e6a606纠正，应用/资源始终同4f64afe。后续记录提交不改已验运行与报告字节。

## 用户提供标准层CAD（2026-12-07，二维审核）

用户上传“以后是邻居1.dwg”，要求按内容改名入工程、重绘各户型及各楼整层、功能配色和标注后审核。原件AC1027、6556251B，精确hash与改名记录见standard-floor-cad-20261207/source-record.json；本地完整副本在.local/source-cad（忽略、不发布）。未用图签模板含个人姓名，公开DXF依赖裁剪删除1324未用块、55非图形代理，保留实际290顶层实体及尺寸间接依赖共152块。采用ODA27.10本地转换；未上传在线转换器。源/公开31474展开实体规范化完整DXF标签与文字匹配，CAD审计0错误/0修复。

新图册references/phmt/standard-floor-cad-20261207/与docs/library同名目录：6张A/B/C东西户型、4张原图楼栋标准层SVG/PNG、11页矢量PDF、4张原始整页显示和公开清理DXF。原1#/2#/4#为3～24层（1-04/2-04/4-05），原3#为10～24层（3-06）。原块90-A/90-B/65-A对应项目89A/89B/65C，仅形态命名对应；总轴距摘录6200×12500、9600×8600、6100×9900mm，非净尺寸或测绘面积。INSUNITS=0，毫米解释有记录。原图号不自动作为最终门牌，既有1号东北用户锚点保持，其他楼号配准置信度未变。

版次/日期/盖章栏空，原CAD不自动合并2025窗改或当前装修修订；未改三维、家具、墙线JSON或烘焙。颜色为独立阅图底层，墙柱/门窗直接转出，结构性质待结构图。新图待用户审核，不替换旧当前图册的已审核图；旧册只刷新来源CAD-01、资料目录和导航。工具/源转换件在work；重建、验证与范围详context/STANDARD_FLOOR_CAD_20261207.md。公开部署结果在完成后另记；release保持。

本地最终检查：新10张SVG零文字互撞/裁切/出框/房名压墙与门，2页4宽8状态通过；11页矢量PDF全部渲染目视、中文与图号提取通过且0栅格。39新文件公开副本/ZIP与hash一致。旧册仅更新465资料/41来源/107资源，既有PDF/18图/6CAD字节保持，4宽/全部短来源与分页链接及Pages11项通过。独立证据validation/standard-floor-*.json，不沿用旧模型或真机验收。

公开验收：功能e40dbd6d6b8184380c2f735adacffc2a383d436f经Actions47802591654成功部署。新册39文件、旧册107文件均实际下载全hash匹配；新10SVG及2页4宽8状态零文字碰撞/墙门相交/裁切/横溢出/页面错误/自动站外请求。旧册4宽、465目录项、41短来源及页码链接通过。公开三应用入口与之前未变的已验shell hash一致，worker/inventory与本地相同；未重复下载全部runtime。Git远程与正式站release仍640878b。证据standard-floor-{deployment,atlas-public,current-atlas-public}.json。后续证据提交不改已验CAD、图纸、PDF、网页或应用字节。

## 89A原始图补查（2026-12-07）

用户要求网上查找更准确的89A户型图。在原图册工作副本干净pull --ff-only至ebd31fe后，通过360/搜狗发现来源并实际访问58爱房、安居客、小区站、透明售房网、楼盘网、酷家乐、房天下与搜狐焦点。新取得58爱房A户型页同一image hash的1264×1358 JPEG，原H01为500×537，保留原字节和全部内容；不认定新尺寸精度或开发商首发。W01第8页xref52的590×779 JPEG直接提取，作为单图便利入口，明确不是新来源。原公示北1900/2600/1700、南3000/3200，进深两链12500mm；当前A-W为镜像，不改模型。

酷家乐同名89.00㎡北链2137/2771/1819口径未明，89.30㎡评测提示缺大门，不采其数值替换公示。phmt.site tid13“1—4幢设计图纸”未登录无权访问；透明售房网公开相册只有一张效果图；未取得更高等级的正式89A施工或竣工平面。记录与原件见references/phmt/89a-source-review-20261207/，同步docs/library。新目录只显示采用结论及短来源入口，原图在来源页；私有合同不入包。

build_89a_source_review.py重建新档案；build_current_atlas.py --refresh-inventory只更新来源/资料目录与包装，不重导原PDF/SVG/PNG/CAD。当前图册新增A89-HQ/A89-DIM两个来源；后续重建registry自动登记。验证与公开部署结果在本轮完成后记录，不沿用旧轮次数充当新增检查。release保持。

本地验证：新档案9文件与下载/提取原字节一致，两图均无EXIF及目视个人字段；3网页×4宽共12页面检查无文档横溢出/失效本地链接/站外依赖。更新后总目录426项、40来源，原图册106资源完整hash/ZIP和21页/18图/6CAD既有内容复核、Pages装配11项通过；本轮未重绘原图册，因此未将旧图目视/烘焙计为新增验收。旧A/B sourceSha为Windows CRLF，当前Git为LF但逐字段JSON完全相同；验证允许仅LF/CRLF两种精确编码并仍要求JSON逐值相等，没有改源文件。证据validation/89a-source-{integrity,local}.json及89a-current-atlas-{archive,local}.json。

公开验收：功能d9355a2d25000c72dac6a43f49a484c7cf9f75f3已由Actions47748395322成功部署。新来源包9文件与当前图册106文件实际下载hash全部匹配；新3页×4宽12状态和总目录4宽/40来源/426项/页码链接通过，零页面错误、文档横溢出或自动站外依赖。公开三应用入口、worker/inventory与未改的本地应用一致；release仍640878b。证据89a-source-{deployment,public}.json及89a-current-atlas-public.json；后续证据提交不改图像、图册或应用字节。

本文件记录 **2026-12-01 及之后**的实现、决策与验证结果。更早的记录已移入 [archive/HANDOFF_2026-11.md](archive/HANDOFF_2026-11.md)，其中的版本号、纹理数量和资源形态只反映当时。

## 文档整理与报告索引（2026-12-04，仅文档/展示层）

按用户审查要求分四批整理仓库文档，不改模型、烘焙与应用逻辑。

P0 事实错误（`87bf2ed`）：README 三处与 TODO 两处的"单 HTML 自包含"改为同站按需 hash 资源（`context/RESOURCE_STANDARD.md` 已覆盖该历史要求）；删除"本轮用户已要求正式发布"，改记 release 仍为 `640878b`、候选 `44158a6` 待发布指令；删除过时的 V16.2 版本行；219 张纹理注明为 89A 入口口径，`assets/static-bake/` 目录实有 236 张。

展示层（`ea1376d`）：`docs/quality-report/index.html` 原本是 11-25 的资产重建报告占位，37 份报告没有索引。该页移为 `rebuild-20261125.html`（`scripts/build_rebuild_report.py` 输出同步改名），新增 `scripts/build_report_index.py` 扫描目录生成索引，日期取各报告首次进入仓库的提交日期，并输出 `report-index.json`。三处入口标题去掉 "V16 · 家装 A 资产重建"后缀——B/C 标题由模板的 `89-A` 替换而来，故只改 `src/house.template.html` 一处；三个 shell 各减 17 字节，与标题字节差一致，无其他变化。`.github/README.md` 重写，补 89B/65C 入口、房间选择与三维常亮，并标明正式站只有 89-A。

结构拆分（`1e20072`）：AGENTS.md 改为按主题归类的现行规则，39 条带日期决议原文移入 `context/archive/AGENTS_DECISIONS.md`；HANDOFF 保留 12-01 及以后，DEPLOYMENT 保留 runbook 与 12 月部署，其余入 `context/archive/`；README 顶部 25 条日期新闻移入 `CHANGELOG.md`，换为当前状态表。修正 DEPLOYMENT 中 `8137572` 那条 12-03 验收记录被错置于 12-04 章节下的顺序问题——原位置是"公开部署验收在push后另记录"的占位句。HANDOFF 标题由"Codex 续接上下文"改为"续接上下文 · 当前实现"。

体积清单（`24d7077`）：`context/CLEANUP_INVENTORY.md` 记录 docs 1.4GB 超 Pages 约 1GB 软限制、`docs/runtime` 1616 个未被 `resource-inventory.json` 引用的文件共 215.4MB、`docs/library` 与 `references/phmt` 重复 273MB 及各报告体积。**只测量不删除**，范围待用户划定。

验证：155 个文档相对链接零失效（归档下沉一层后已补 `../`）；重建三入口、`test_pages_assembly.py` 11 项通过；`verify_resource_packages.py --content-only` 为 2063 项 426,166,916 字节，与 12-04 审核一致。该脚本会改写 `validation/middle-decor-resource-packages.json` 的 shell 字节，属 12-02 轮证据，已复原不提交。本机无系统 Python，构建用 Blender 5.3 自带 3.13 在 `work/buildenv` 建隔离 venv，未改系统环境。

注意：GitHub 仓库首页取默认分支 `release` 上的 `.github/README.md`，当前仍是 66 行旧版；本轮新版在 main，须等正式发布合入才会生效。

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


---

2026-11-30 及更早的实现日志见 [archive/HANDOFF_2026-11.md](archive/HANDOFF_2026-11.md)。

## v1.2最终正式站验收

54593b4同步main/release经Actions47991221041成功，根站及main实际元数据已更新。正式6页12画面、三模式/昼夜/门态/装修/C镜像、媒体四宽108跳转/6文件hash、两站scope/设置前缀隔离、报告24文件四宽通过；74runtime样本及2063清单与同日完整公开证明逐项一致，旧资源3项404。无新增异常，零页面错误/站外运行请求/设置写入。validation/release-v1.2-formal-*.json与报告published-acceptance.json留证。2230622首次流程成功但根站旧版保留为异常观察，根因未证明；独立提交重部署解决。最终记录只补证据，应用/模型/媒体/runtime不变，部署验证后创建v1.2标签和GitHub Release。
