# 按需资源与独立缓存

长期制作和验收规范见[RESOURCE_STANDARD.md](RESOURCE_STANDARD.md)，覆盖下文初版实现。当前manifest v2：原量化模型用`model-bytes-v1`传输，家具索引用`delta-int32-v1`，兼容光照在需要时取`image-pack-v1`通道分包；均在加载层还原原数据。PNG在构建传输层逐文件选择更小的无损版本，原烘焙文件不变。metadata/引擎/common并行获取、按顺序执行，索引与模型并取。三户型common复用同一URL，首次记住页面直接传已有HTML，不再补下载。缓存更新为180MiB/2048条、最近使用与核心代码优先，支持`.bin`包。冷/热/像素与公开传输以本轮`resource-optimization`证据为准。

2026-12-02用户要求拆分资源、按当前需要下载、独立缓存，以降低网页打开时下载压力。该要求覆盖此前单HTML自包含；运行资源仍全部同站提供，无CDN。保存/账号仍`enabled:false`，CacheStorage仅存网页资产，不存用户会话或设置。

`python src/build_house.py`仍先校验原始烘焙、模型和纹理输入hash。`split_resources.py`从完整构建数据抽出相同内容，输出A/B/C轻量HTML和`docs/runtime/{kind}-{sha256前20位}.{ext}`。图片从base64恢复原PNG字节，模型保留原量化数组；三套户型共用相同引擎、普通逻辑、模型和贴图。构建索引`docs/resource-inventory.json`包含完整SHA256/体积，发布时与HTML及worker一起拷贝；禁止只发布入口HTML。`--standalone`额外在`work/resource-build/`生成单文件，供归档/效果比较，不把它发到站点。

`resource-loader.js`先建立部署路径内worker控制，最多等待2秒，不能注册时继续普通HTTP。JSON/JS按4并发请求，metadata只包含当前户型及图片URL。当前装修为毛坯时不加载家具，切家装A后加载设备对应LOD、当前户型使用的模型及家具采样索引；模型就绪后再运行原家具构建。初始旧guest/account装修只读恢复所需模型，仍不登录/请求云服务。材质贴图在实际使用时加载，初始毛坯不请求临时默认木材贴图。

固定烘焙按实际权重加载PNG：夜晚不请求日光，灯关不请求灯基底，镜像太阳在选择后取。室内反射按相机当前房间加载，不预缓存全部房间。固定状态匹配时不下载兼容建筑图；门态/材质/顶板变化需要兼容照明时，`houseFallbackLighting`只加载当前侧与昼夜所需贴图，原uv2与旧算法不改。二维不请求兼容光照。测光在光照数据稳定后继续平滑自适应。

`resource-sw.js`作用域为所在部署目录：main只控制`preview/main/`，不会控制release或feature。只拦截固定白名单的hash资产和三套入口导航。资源cache-first；页面network-first，8秒网络超时后回退已访问页。首次控制后补存当前小页面，热访问不重复补存。gzip响应被Fetch解压后，写缓存时移除旧Content-Encoding/Length，避免再次解压。失败响应不缓存；并发同URL复用请求。

资源缓存约180MiB/420条，12个新请求后分批维护较早条目；缓存额度/权限失败回退普通网络，不阻断网页。独立缓存不会因为HTML或worker小改动清空。资源名称变则按新名称取，旧内容在缓存上限维护时淘汰。新部署不应盲目删浏览器资源缓存；原release无worker时不能在其根目录注册main的worker。

断网只能复用已访问页面和已下载状态；此前未取的户型/时段/模型不保证可用。HTTPS/localhost可启用Service Worker；不支持API时使用普通浏览器缓存。Windows WebKit的offline transport模拟发生internal error，本轮只确认该引擎在线缓存与渲染，不当作真机Safari/微信离线通过。

验证：`verify_resource_packages.py`核全量hash、40个原模型LOD与几何/原烘焙输入不变；`verify-resource-loading.cjs`核当前包选择、两档LOD、昼夜/镜像、房间反射、兼容光照、热缓存和已访问断网；`verify-resource-recovery.cjs`检查慢加载、503、缓存拒绝、家具重试；`verify-resource-saved-state.cjs`核guest/account旧缓存只读和0云请求。`compare-resource-rendering.cjs`比较相同机位/曝光的嵌入与分包画布。`measure-resource-downloads.cjs`在本地gzip审计HTTP服务记录服务器发送字节，禁用普通HTTP缓存，独立worker保留；服务脚本与中间数据在work，不提交。

公开验收使用`verify-visual-audit-deployment.py`比较三HTML与Pages装配；`verify-resource-deployment.py`逐文件比较全部hash资产和worker。Pages装配保留相对路径和preview存储隔离，不重写hash资产。报告为`docs/quality-report/resource-loading/`，不把本地传输字节或模拟设备称为固定加载速度/真机性能。
