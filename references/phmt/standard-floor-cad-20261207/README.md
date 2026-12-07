# 标准层CAD复核图册（2026-12-07）

[审核图册](index.html) · [PDF](review.pdf) · [原始出处 CAD-01](s/CAD-01.html) · [完整包](review.zip) · [图纸数据目录](manifest.json)

6张户型（A/B/C及东西镜像）、4张原图号楼栋平面。原1/2/4号为3～24层，原3号为10～24层。原块90-A/90-B/65-A分别对应项目89A/89B/65C，面积口径与最终楼号未因此确认。

直接保留清理版CAD线位，功能底色及新标注单独分层。原DWG因未用图签含个人姓名只在.local/source-cad中本地完整保存，不提交、不打入ZIP。公开清理DXF仅导入实际图纸依赖，原始整页显示版从CAD-01访问。

本册CAD版本日期未标，不自动合并2025窗改、用户装修方案或未知竣工修订。无正式结构图，不将厚墙/填充认定为承重或可拆。仅本轮2D审核，不改模型与烘焙。

重建：`python scripts/build_standard_floor_atlas.py`，再运行`node scripts/export-standard-floor-atlas.cjs`，最后`python scripts/build_standard_floor_atlas.py --finalize`。依赖ezdxf 1.4.5；字体显示替换simhei.ttf，原字体在原件中保留。中间工具和转换件在work，公开输入固定为files中的清理DXF。
