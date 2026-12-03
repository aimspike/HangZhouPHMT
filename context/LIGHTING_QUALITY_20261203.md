# 光照质量与下载评审 · 2026-12-03

本轮用户允许增加烘焙算法质量、计算时间和数据规模，并要求效果图与数据对比；同时继续完成89B花洒和全部户型门连接检查。只推main，release保持。

## 配方与原理

固定状态继续使用Blender 5.3 / Cycles OptiX离线路径追踪，网页解码后以WebGL1实时显示。天光、三个太阳时段、灯光、AO分离为线性基底，不恢复运行时路径追踪。新配方`cycles-lightmap-v2`通过`scripts/lighting-quality-profile.json`显式版本化，正常构建核对实际制作脚本、配方和几何输入hash。

| 参数 | 本轮几何修复后的基准 | 高质量配方 |
| --- | --- | --- |
| 建筑/家具/AO采样 | 2048 / 1024 / 256 | 4096 / 4096 / 1024 |
| 漫反射/最大反弹 | 4 / 5 | 6 / 8 |
| 电脑建筑图集 | 1024² | 1536² |
| 手机建筑图集 | 1024² | 1024²，由同一高质量HDR逐chart面积积分 |
| 反射采样 | 32 | 128 |
| 电脑/手机反射 | 共用256×128，8位sqrt | 512×256 / 256×128，均16位sqrt |
| 建筑间接光降噪 | OIDN RT HDR，追加5点高斯平滑 | OIDN RTLightmap，高质量默认，逐chart，取消额外高斯平滑 |
| 图集边界 | 4px，逐面独立 | 两档独立打包和4px填边 |

RTLightmap专用于HDR光照图，依据[官方文档](https://www.openimagedenoise.org/documentation.html#rtlightmap)。本机Blender内置的OIDN核心缺少该模型权重；直接在同一进程加载完整DLL会与先加载的同名核心混用。`setup_lightmap_denoiser.py`将官方2.5.0完整工具包安装到忽略的`work/tools/`，核对固定SHA256；`denoise_lightmap_v2.py`在隔离持久Python进程使用float32二进制管道处理独立chart。均匀场、重复输入一致性与非负有限值小样先通过再烘焙。

增加采样主要减少随机误差，增加反弹改善较深室内的间接传输；更密图集增加局部阴影表示能力。它们不会改变原光源强度、太阳方向、曝光范围或修正任意模型错误。家具仍用原高/手机网格的顶点照明，曲面滤波半径保持；本轮没有加密原家具几何来冒充光照改进。

## 数据与运行代价

大PNG和反射使完整资源库增长，当前场景仍只加载所需户型、LOD、时段、灯基底与房间反射。电脑选择1536图集，触屏/微信UA/小视口选择1024；声明纹理上限低于3072时也选小图集，家具高/手机LOD独立决定。手机不先解码或下载电脑图集。

手机缩减在线性HDR数值中逐独立chart做面积积分，按手机chart尺寸独立排图再填边；不能整图缩放跨越无关墙面。反射也在线性HDR中先缩减再16位编码。原PNG保持数值通道，不做有损图片压缩。传输层使用已有选择性PNG无损重压缩和内容hash URL；相同天空/灯光/AO数据跨镜像共享缓存。

`external-png-v1`将canonical JSON中的重复Base64改为安全的`$png:assets/...`引用，原PNG字节仍存仓库，正常构建读入并发布相同像素的hash资源。在线manifest继续v2；standalone只在work中水合为单HTML。此项减少的是仓库/构建元数据重复，旧在线网页本来已拆分资源，不能把它当成首开下载量下降。

建筑GPU光照纹理：原8MiB，电脑本轮18MiB，手机8MiB。该数字不包含全场模型、PBR、反射PMREM、渲染目标或浏览器开销。解码缓存上限电脑160MiB、手机48MiB；另有当前照明组合缓冲。独立网页资源缓存仍按180MiB/2048项维护。

## 公平比较与验收

基准包含本轮已修好的门、花洒、阳台背架和电视底座，六套原参数完整场景重烘焙后冻结。新旧使用同一模型、相机和角度；30个机位覆盖三类户型、桌面/手机、清晨客厅/正午客厅与卫生间关灯、夜间主卧常亮和三维正午常亮。每个新画面同时提供基准固定曝光和实际自动曝光，等待照明、反射与适应稳定，图像只作WebP编码。

下载测量关闭浏览器HTTP缓存、保留独立Service Worker缓存，使用同一HTTP服务器记录真正发送的gzip正文与PNG/二进制字节；12组户型/设备/夜间三维与正午室内，分别记录冷/热请求。公开部署再核对实际Content-Encoding、Content-Length/响应体及变更hash资源，不能将本地传输预算称线上实测。

没有独立参考真值，不报告PSNR/SSIM或“质量提高百分比”。亮度分布、墙面去趋势残差仅描述显示像素，包含材质和编码误差；真实视觉结论由同机位图复核。六任务最多两个GPU进程并行，进程耗时含共享竞争，不能当独占机器性能比较。

验证入口：`verify-lighting-quality-data.py`、六套`verify-lightmap-charts.py`（含手机）、`verify-resource-png.py`、`verify_resource_packages.py --content-only`、`verify-lighting-profile-selection.cjs`、`capture-lighting-quality.cjs`、`measure-lighting-quality-downloads.cjs`。门/安装及建筑源验证见`FIXTURE_DOORS_20261203.md`。进一步覆盖固定/兼容状态、镜像、家具显隐、三维/夜晚常亮、真实鼠标拖动松手、时段过渡、冷/热/已访问断网、资源失败与横屏坐标命中。

任意门态、材质或顶面改变仍是近似兼容间接光，保留当前门段遮挡与实际场景反射；不宣称全部组合重新物理求解。手机/WebKit/缺扩展和纹理上限测试属于软件模拟，不能宣称真机微信性能、发热验收。

实际参数、六包耗时、数据体积和画面：[光照质量对比报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/lighting-quality/)。
