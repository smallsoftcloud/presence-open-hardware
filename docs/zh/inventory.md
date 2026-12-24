# 项目完整清单与发布准备状态
[English](../en/inventory.md) · [首页](../../README.zh-CN.md)

| 文件路径 | 内容及状态 |
|---|---|
| README.md / README.zh-CN.md | 项目缘起、理念、模式、状态及导航 |
| LICENSE.md、LICENSES/ | 许可范围及两份标准许可原文 |
| CHANGELOG.md | 版本记录 |
| CONTRIBUTING.md / CONTRIBUTING.zh-CN.md | 只读仓库及独立Fork政策 |
| docs/en/、docs/zh/ | 各6份对应文档：设计、样机、电子、安全、材料、清单 |
| build_cad.py | CadQuery参数化建模源文件及几何检查 |
| drawings.py | A3尺寸工程图生成程序 |
| requirements.txt | CAD和制图依赖 |
| validate_repository.py | 只读文档链接、清单及几何记录核验 |
| cad/ | 13 STEP：骨架、两横梁、四夹爪、护板、插片、轴、三装配；9 STL：不含轴和装配的9个可打印参考件；1个1:1 DXF |
| drawings/Presence-v0.2-Mechanical-Drawings.pdf | 共用6张英文尺寸A3图，样机指南有中文索引 |
| hardware/bom.csv | A1–A10双语初步物料表 |
| validation/CAD-validation.json、fit-range.csv | 原始数学检查，11配置、77离散角度 |
| .gitignore | 排除本地运行文件 |

## 尚未完成 / 可贡献事项
- 纸板外廓、打印假机适配、人体工学、实物尺寸、真实接听窗及逐型号/保护壳适配数据。
- 铰链与夹爪防脱、紧固件、盖扣、软垫、皮料展开及可加工圆角。
- 安全应急释放、实际锁扣、机械载荷与热分析。
- 电路、PCB、电池保护、外壳、配件型号及定时固件（不需要也不开发手机App）。
- 台架、实物安全与耐久报告、DFM、合规评估、正式签批量产图。无成品或正式售价。
- 此v0.2档案仅公开设计参考资料；原仓库由所有者控制修订，独立制作者自行进行安全及合规评审。不得暗示Smallsoft销售或支持第三方产品。

旧商业方案的售价、利润、经销合同、防绕过、供应商联络等资料单独保存，不进入本仓库。保留CAD、工程图及技术设计；机械文件共用，尺寸图使用英文标注，中文指南提供对应索引。未将原内部商业PDF纳入拟公开目录。
