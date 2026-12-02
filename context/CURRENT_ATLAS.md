# 当前平面与外立面图册（2026-12-02）

2026-12-02制图修订：当前图册18图按[制图与原图复核规范](DRAWING_STANDARD.md)重制；四栋外观/入口、改窗后立面和材料细部使用W01可见提升图像，原JPEG字节登记来源；平面采用分层SVG线稿，新增6份毫米DXF。注释置图外并检查文字与图片/墙/门/楼栋碰撞。原始整页仍只通过短来源链接进入，四向施工立面缺件，未造窗格。三维和烘焙不变。


2026-12-02楼号纠正：当前采用北排西2东1、南排西3东4；1号楼东北靠诚业南路由用户确认，2/3/4按销售鸟瞰相邻关系暂定配准，未获正式门牌对照。G01/P03只提供工程号，不直接作为最终楼号；原图保留，旧复核结论撤销最终门牌用途。见[编号核对与原图问题](../references/phmt/building-number-20261202/README.md)。三维环境同步位置，室内/烘焙保持。


用户要求整理所有资料，重绘所有户型、小区平面和各楼外立面，相同部分合并。后续明确报告仅保留最终数据，原始数据通过短链接查阅。

- 新入口：`references/phmt/current-atlas-20261202/`，公开副本`docs/library/current-atlas-20261202/`。
- 21页PDF、21书签、18张SVG和18张PNG。无原图嵌入、无原件附录。PDF有60处简短来源注释链接，可在离开本机后使用。
- S01总平、S02交通消防配套、S03四栋首层轮廓；A/B/C各自米制当前墙线及镜像；三户型四向外窗/入户门立面、当前变更窗；四栋四向整理示意；共用外墙做法合并。
- 408项既有公开references资料单独建立可搜索/分类目录，含规范化文本LF或二进制原字节SHA256、路径与采用状态；重复文件只登记，不删除。34个来源入口保留发布方、日期、原始网址和归档副本。M-A/B/C等派生数据链接固定到编制基线Git提交，防止随main后续改变。
- 小区几何依据G01正交概化、四栋均24层；楼号另按NUM-01采用北排西2东1、南排西3东4。1号东北用户确认，其余图面配准暂定，不推定户号方向。场地面积仅采用原图明示601/225/100/60平方米，不从概化轮廓计算面积。
- A当前去内衬墙，B/C保留900mm内衬墙；全部阳台和平台不加未来封窗。平面使用当前项目共同数据，不以此次资料报告修改3D建筑。A模型7个窗开口（含现有书房侧窗），B6、C4；原公示图的推断和当前模型不得混称正式施工数据。7/7/5扇当前入户及房间门以开口符号转录，成品门交付未推定。
- 暗红标记仅逐段转录当前源的实黑区域，未确认承重。普通窗竖向和部分窗格缺尺寸，图上用符号占位。整栋南向与侧向从W01效果归纳，北立面缺完整正投影，只表示24层体量并标缺件。全部整栋图为形态整理示意，窗列/首层/屋顶不得作为施工尺寸或实际窗数；共用材料与构件可合并，不认定四栋施工立面完全相同。
- 所有原件继续留在既有资料库。G01/G04仅使用脱敏公开版本，不恢复私人合同或历史敏感文件；赞赏付款码保持。
- 五个旧目录入口和ZIP/hash同步指向新图册；旧PDF/图纸作为历史保留。`link_current_atlas.py`更新导航与包装，旧builder/template也保留链接。文本包装规范化LF，避免Git checkout的CRLF使CSV/hash/ZIP彼此不一致。

开始C:/PHMT的main d56452a有其他会话的家具改动，未stash或覆盖。按git-sync-before-feature创建`work/current-drawing-atlas`独立Git工作区，跟踪origin/main，干净状态`pull --ff-only`成功。前轮独立分支仅处理图册；本轮另修正src环境楼号位置及重构网页资源，不改室内建筑、assets、plans或烘焙。后续同步远程并按普通main流程提交推送；不发布release。

重建：`python scripts/build_current_atlas.py` → `node scripts/export-current-atlas.cjs` → `python scripts/build_current_atlas.py --finalize`。`python scripts/link_current_atlas.py`可同步旧目录导航，之后需重新生成当前资料清单以包含旧目录新hash。

本地验证：`verify_current_atlas.py`通过当前三类源数据相等、外侧尺寸链、正交、六向平面、所有门/窗/实黑、21页无栅格原图、34来源及60PDF注释、408条全覆盖、77资源hash/78ZIP成员、5旧库与ZIP、隐私阻止清单和赞赏码。`verify-current-atlas.cjs`通过1280/390/320/740四宽、21打印页无溢出、18SVG文字边界、60相对目标、34来源页、原件页码、目录搜索筛选、0外部依赖请求/0页面错误。21页最终PDF均渲染目视，Pages装配11项通过。手机视口是浏览器模拟。证据`validation/current-atlas-{archive,local}.json`；公开7ca8ecb已验证：79资源与本地逐项匹配，4视口/21打印页/18SVG、34来源页及页码链接、408项目录搜索筛选、60相对目标通过；5个旧库更新后的目录与ZIP均匹配。证据`validation/current-atlas-public.json`、`validation/current-atlas-deployment.json`。正式release未发布；后续文档证据提交不改变图册资源。

本轮修订验证：21页PDF逐页渲染目视，417资料/38来源/67PDF来源注释、81资源hash及82ZIP成员、五旧库包装与四宽检查通过；新楼号档案含3张原下载图与独立ZIP。8组PC/390手机实际WebGL检查1—4栋位置、A/B/C、24层、默认18层、夜晚常亮、屋顶0缺口及0保存写入通过；原件、室内建筑和烘焙相对9030436完全不变。合并最新家具显隐/紧凑入口修复后，资源1514项115100838字节、Pages11项通过。见validation/building-numbering-local.json。


楼号修订公开验收：功能提交2078e71d5d9132ecd700141d3c2384d10767aa65已部署main。公开三应用入口与1514项runtime共115100838字节全部匹配；新编号资料库9资源（含3张原下载图和ZIP）逐字节匹配；当前图册83资源、21页/18图、417项目录/38来源、4宽/67PDF来源注释与原件页码入口通过；8组桌面/390手机真实WebGL位置、A/B/C、24层、夜晚常亮及0保存写入通过。正式release仍640878b81259a5eceeb9f7caa5a9b27c6b33ae07。证据validation/building-numbering-{public,deployment,archive-public}.json及current-atlas-public.json。手机为浏览器模拟，后三栋仍是图面配准暂定，不因程序验证通过而升级为正式门牌核准。

本轮本地验收：21页PDF逐页渲染目视，18图字体边界/图像/墙门/楼栋覆盖检查为0；13个可见提升方案对象与原PDF JPEG字节完全一致，6个mm DXF重新读取审计均0错误0修复；417目录、38来源、67PDF来源链接、104公开资源、102资源hash/103ZIP成员及四宽浏览通过。完整报告约5.7MB；矢量斜线避免打印栅格pattern膨胀。05ab15e基线下原件、src、assets、plans和全部三维运行资源无改动。证据atlas-drafting-{local,scope}.json、current-atlas-{local,archive}.json。

公开验收：dfbf4f506046b9c9ef0a6a76270d6b02a9bc8d76已部署main。104资源逐项匹配，21页/18图、417资料/38来源、6CAD下载、四宽与来源入口通过；18图实际字体无互撞、无覆盖图像/墙门/楼栋、无越图框。13原JPEG字节不变。公开三应用入口按Pages隔离装配比对一致；release640878b保持。证据atlas-drafting-{public,deployment}.json及current-atlas-public.json。后续证据提交不改图册或应用。
