# 三户型启动与效果审计 · 2026-12-01

状态：本地修复与最终复核完成，main公开部署验收待补记。审计于2026-12-01开始，最终复核跨至2026-12-02。

[完整在线图册与修复前后对比](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/audit-20261201/) · [报告HTML](../docs/quality-report/audit-20261201/index.html) · [逐帧数据](../docs/quality-report/audit-20261201/audit-data.json)

## 范围

89A西/东、89B原图/镜像、65C原图/镜像；毛坯和家装A；清晨/正午/黄昏/夜晚；桌面、手机模拟、WebKit及扩展缺失回退。实际WebGL画布，照明/反射就绪且自适应曝光稳定后采集，无截图后期调亮。手机和微信UA为模拟，不代表真机微信。

## 已发现的问题

| 编号 | 影响 | 根因与处理 |
| --- | --- | --- |
| AUD-01 | 下载过程中误报三维启动失败 | 旧15秒计时从HTML头部开始。区分下载/建场景/首帧，下载和后台不计入图形超时，真实错误继续显示。18秒分段传输、后台恢复、WebGL不支持均复现验证；补齐6.5秒context丢失后的failed/error恢复及空属性诊断。 |
| AUD-02 | B/C沙发、冰箱、洗烘柜正反面错误 | 资产局部正面不同；逐项按使用面校正，重新导场景和烘焙。 |
| AUD-03 | B/C卫生间和阳台洗漱柜背板朝外 | 靠墙面与正面未分开处理；镜面、盆口、柜门朝使用侧，背板贴墙。 |
| AUD-04 | 餐椅与书房椅朝向错误 | 南北布置没有同步局部朝向；餐椅朝桌心，书房椅朝书桌。 |
| AUD-05 | 厨房缺龙头和灶具，油烟机为黑盒 | 柜体模型不包含独立细节；补封闭曲管龙头、出水嘴、双灶盘、旋钮，以及烟管/滤网/控制条，按盆与灶中心对齐。B烟机与灶具移至侧窗外的实墙段，更新原图/镜像烘焙后复核。 |
| AUD-06 | C厨房门扇挡住灶台视线 | 原角度虽无实体碰撞但视觉遮挡明显；原门洞保持，换另一侧向内开启，扫掠及通路重新检查。 |
| AUD-07 | 反复切楼层积累几何 | 示意楼层重建前未dispose旧线几何；清除前释放，压力检查数量稳定。 |
| AUD-08 | 90度旋转后出现贴墙偏差 | 非对称资产在旋转前居中；改为旋转后按实际包围盒定位。C沙发北移15cm，恢复卧室与阳台连续通行。 |

## 现有渲染边界

AUD-09：任意改门态、自定义材质后不能继续使用默认状态的固定光照，当前回退到兼容照明和动态反射。已复核无旧反射继续显示，但与固定烘焙仍有质感差别；这是尚未消除的限制，不能称所有门态均同样精细。

无窗储藏间白天关灯较暗，夜晚开灯后可用，本轮没有通过抬高全屋曝光掩盖。单HTML仍约50–59MB，修复误报不等于消除首次下载等待。小区/街道和楼内定位仍为资料示意，B/C未标节点仍为比例估算，900mm内衬墙与不封平台/阳台方案保持。

## 验证与交付

| 检查 | 结果与证据 |
| --- | --- |
| 实际画面 | 最终236张（A84/B84/C68）及32张旧版基线；10组同机位前后比较。图册逐张保留曝光、亮度和静态/反射诊断，全部曝光稳定，无后期调亮。桌面/手机、原图/镜像逐房间目视复核。 |
| 启动 | 18秒实际流式暂停、后台16.5秒后恢复、WebGL不可用真实报错、丢失context 6.5秒后恢复通过。[startup-streaming.json](../validation/startup-streaming.json) |
| 灯态/切换/兼容 | B/C五环境共320组合，含四时段×显式灯态×装修×镜像；房间/视图/楼栋/户型跳转、存储暂停0写入、0外部请求。[visual-audit-families.json](../validation/visual-audit-families.json) |
| 几何和通路 | B7门/C5门各25步扫掠、闭合、家具避让、80mm网格房间连续通路及屋顶0缺口；三套建筑bake-source与实际导出相等。[geometry](../validation/visual-audit-geometry.json)、[scene](../validation/visual-audit-scene.json) |
| 接缝与稳定帧 | 三户型厨房/卫生间/主卧/次卧/阳台共15近景，照明就绪后等待6秒，再间隔2秒复拍，烘焙更新与反射revision保持；B/C各32次切层，同为18层的几何数量不累积。[visual-surfaces.json](../validation/visual-surfaces.json) |
| 烘焙图集 | B427面/C313面及镜像，4px gutter、无图集重叠，编码后13320组边缘相等。[B](../validation/visual-audit-b-charts.json)、[B镜像](../validation/visual-audit-b-east-charts.json)、[C](../validation/visual-audit-c-charts.json)、[C镜像](../validation/visual-audit-c-east-charts.json) |
| 模型、地面和鼠标 | 850份原资产拓扑通过；地面四环境144诊断视角0旧底板穿出；A16组真实鼠标交互光照/缓存连续。[拓扑](../validation/rebuild-topology.json)、[地面](../validation/visual-audit-ground.json)、[鼠标](../validation/mouse-release-visual-audit.json) |
| 离线与构建 | 三套单HTML分别在PC/390手机模拟从file://启动，阻断HTTP/HTTPS仍正常加载全部烘焙、PBR和静态反射，无网络依赖。[visual-audit-offline.json](../validation/visual-audit-offline.json)。正式构建通过：A57,945,149/B58,714,227/C50,820,523字节；Pages装配10项通过。 |
| 报告 | 1280/390/320/740四宽度各60筛选组合、236图片通过，250个资源逐字节匹配、链接有效。[visual-audit-report.json](../validation/visual-audit-report.json) |

中间检查曾发现测试自身将正零/负零当作建筑变化，以及拿不同楼层可见几何数量直接比较；已改为JSON导出规范化比较、预热后同层比较，保留原始诊断在work。一次WebKit等待超时独立复核通过，最终五环境矩阵均通过，不把超时的未完成记录当作通过证据。

原A建筑/家具和全部烘焙不改；B/C改变的家装重新导出和生成照明/AO/反射。C在后续仅修改B分支时重新独立导出全场景，bare/a/a-mobile逐项完全相等后同步公共源hash，生产构建继续严格校验输入，并未放宽过期数据门禁。Blender母版只保留work，中间文件及.local不发布。

仅推main，不自动发布release。公开验收完成后追加提交、实际三套HTML装配hash和报告资源复核结果。
