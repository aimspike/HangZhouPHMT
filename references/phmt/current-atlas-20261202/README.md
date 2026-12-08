# 璞荟铭庭当前平面与外立面图册 · REV.06

[在线图册](index.html) · [25页PDF](current-atlas.pdf) · [完整图纸包](current-atlas.zip) · [全部资料目录](inventory.html)

2026-12-08。22张SVG/PNG：六张CAD户型、四张CAD标准层、小区三图、三张CAD门窗四向定位、独立窗改页、四栋公示提升图与合并外墙做法。

本轮按用户要求，以[标准层CAD图册](../standard-floor-cad-20261207/)修正六张原模型近似平面。墙柱/门窗/填充及分区保留CAD图册原线位，W/E仅指CAD左右，不证明最终门牌或地理朝向。ST-1/2/4为原图3～24层，ST-3为10～24层；首层/缺失楼层不推绘。

- CAD-01是二维平面几何依据；总轴距A6200×12500、B9600×8600、C6100×9900mm，不是净尺寸或面积。
- A/B/C-ELEV按CAD门窗块定位；宽度是符号平面跨度，竖向尺寸未知用断开定位带表示，不冒充窗高/窗台/下单尺寸。
- W-CURRENT保留W01公示窗改与既有项目修订，作为独立版本。未标版次的CAD没有自动合并2025窗改、A去墙或B/C内衬方案。
- 小区三图仍用G01/BN01/NUM-01；1号东北用户确认，2/3/4配准暂定。CAD没有总平/指北针，不据其图签替换最终楼号。
- 提升外观仍用W01真实可见图像；原标楼号与CAD原楼号/最终门牌的对应待核。完整四向施工立面缺件，不编造窗格。
- 原墙柱和填充不证明承重或可拆。阳台和设备平台不新增封窗。三维模型、家具、光照与正式release本轮不改。

10个DXF直接保留清理源CAD的楼层依赖。六个户型文件用XCLIP裁剪，底层保留整层上下文；不支持XCLIP的查看器应使用同名SVG阅图。原私有DWG不入包。出处通过CAD-01等短链接查阅，正文不放原始整页。

图纸逐项对应见[cad-basis.json](cad-basis.json)，开口符号与CAD块句柄可追溯；[CAD目录](cad-provenance.json)。资料目录共465项，原公开资料原位保留。

重建：`python scripts/build_current_atlas.py` → `node scripts/export-current-atlas.cjs` → `python scripts/build_current_atlas.py --finalize`。
