# 发布前准备 · 2026-12-02

结论：已等待相关会话完成并整理候选技术基线；**未正式发布**。AUD-09修复与公开验收见下方证据，AUD-10/11/12仍保留。用户此前“有问题先不发布”的要求不因准备工作而解除。

- 候选：main `cab49c00a8fbfe76950ad182edea87061a4e0f40`。
- 正式版：release `640878b81259a5eceeb9f7caa5a9b27c6b33ae07`，保持不变；当前正式标签v1.1，未创建下一版本tag。
- [在线准备报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/release-preparation-20261202/) · [本地HTML](../docs/quality-report/release-preparation-20261202/index.html) · [完整机器数据](../docs/quality-report/release-preparation-20261202/preparation-data.json)。

## 相关会话与候选

「资料收集整理」已完成18图/21页PDF/6CAD并进入main；「效果提升 功能开发 问题修复」已完成AUD-09与移动镜头检查。完成状态和验证摘要见preparation-data.json。固定候选后工作区干净、main与upstream一致；release是其祖先，可按项目快进流程推进，但本轮不执行。

## 对正式版的主要变化草案

1. 三类独立户型及镜像、真实楼/层/户入口与资料待核说明；B/C家具及床头位置、门停靠、通路修订。
2. 自动曝光及三维光照、夜晚常亮、家具显隐保持装修照明、AUD-09兼容照明修复和移动镜头验证。
3. 当前图册、来源目录、建筑线稿、21页PDF及6份毫米CAD；原资料和地理门牌待核范围保留。
4. 轻量HTML、同站hash资源、当前状态按需下载、独立缓存与失败提示；原模型/光照数据按资源标准验证。
5. 账号和设置保存继续暂停，已有数据只读恢复；未恢复透明结构、总层数/层高控件或路径追踪。

## 技术检查与证据

候选本地inventory全量hash、公开三HTML/worker/inventory一致、正式release版本保持；11项Pages装配与隔离检查通过。修复组合/移动镜头/公开验收的实际数量与证据路径以preparation-data.json为准，避免把历史全量图册当成最终候选全量重测。

修复证据：[P1照明修复与移动镜头报告](https://aimspike.github.io/HangZhouPHMT/preview/main/quality-report/p1-lighting-motion/)。本地504回退状态、236移动场景/15,358帧、144地面诊断；公开108回退状态和20移动场景/1,133帧通过。默认三户型同机位像素不变。110组房间实际平移，6组被墙/家具阻挡，仅保留旋转与松手检查，未强行穿墙。

公开已验应用提交为9b109b0，候选cab49c0只追加公开证据/TODO记录；三入口和资源字节一致。1542未变资源沿用前次公开完整验收，本轮复核全1543本地hash及公开新共用脚本、索引、worker；不声称重新下载了全部公开资产。

## 尚未达到正式发布条件的事项

- AUD-10横屏＋被小区入口覆盖；AUD-11夜景总览偏暗；AUD-12次卧0.485m局部通道限制。未自动豁免，仍在TODO。
- 现有`docs/promo/`视频和六宫格来自2026-11-26，不能标成新候选实录。已整理六个拍摄主题；正式素材应按最终候选重录重拍、检查字幕/灯态和画面，不先拍测试中的版本。
- 新版本号、最终宣传素材与未解决问题的发布处理尚未完成；不创建tag、GitHub Release或推进release。
- 真机微信、持续帧率/发热和未核门牌资料边界保留；软件模拟不能替代。

## 后续执行顺序

处理剩余发布问题 → 固定新的候选SHA → 按受影响范围重验并核公开 → 制作最终视频/六宫格与变更说明 → 获得正式发布指令后快进release → 核对根站/预览两份metadata、全部当前资源及分享链接。回退参考为当前正式release `640878b81259a5eceeb9f7caa5a9b27c6b33ae07`；这里只记录，不执行回退或强推。

公开准备报告验收：d0d026aa50f33aa584a638441c3a7ca0dbd328af由Actions46910888948成功部署main，3个报告文件与本地hash一致，1440/390/320/740四宽无溢出，三项未解决事项/证据和看房链接正常。公开main metadata为d0d026a，正式release仍640878b。证据validation/release-preparation-20261202-{local,public,deployment,candidate}.json。此后验收记录提交不改候选应用或准备报告内容。
