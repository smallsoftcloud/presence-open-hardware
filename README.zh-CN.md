# Presence · 在场
**面向自主手机使用的开源硬件设计** · [English](README.md)

> Smallsoft Pty Ltd 的一项独立开源硬件设计探索，并非公司的商业产品线。

Presence 最初源于一个软件实验：能否让手机在一段时间内限制自己刷屏？但系统的最终控制权仍在机主手中，软件限制可以被撤销。于是我们转而探索独立于手机的物理机制。目标是在需要时主动停一下，而不是让装置夺走机主的控制权。

Presence 是一款可调节的通用手机皮夹，具有两种模式：随时开合的**在场模式**，以及可选的 5／10 分钟**定时模式**。希望尽量保持正常来电接听，始终保留紧急取用能力。不需要手机 App、联网、账号、配对或数据连接。克制的皮革质感适合会议桌和日常交谈。

**当前：v0.2 实验性设计参考（工程适配模型），并非完整产品。** 仅完成几何设计，不是经过验证的产品或可直接量产的方案。尚未完成硬件安全、电气、真实手机、接听和合规验证。机械应急释放、锁扣、PCB 与电子组件均待深化。初期适配仅使用无源假机。

## 资料入口
- [设计规格](docs/zh/design.md) / [Design specification](docs/en/design.md)
- [样机与 CAD](docs/zh/prototype.md) / [Prototype & CAD guide](docs/en/prototype.md)
- [安全、免责与测试](docs/zh/safety.md) / [Safety & test plan](docs/en/safety.md)
- [电子控制与状态](docs/zh/electronics.md) / [Electronics & state logic](docs/en/electronics.md)
- [材料清单](docs/zh/materials.md) / [Materials and parts](docs/en/materials.md)
- [完整清单与完成状态](docs/zh/inventory.md) / [Complete inventory and readiness](docs/en/inventory.md)
- [仓库维护政策](CONTRIBUTING.zh-CN.md) / [Repository policy](CONTRIBUTING.md)

## 许可与责任
原始创意与设计方案：**Smallsoft Pty Ltd**。© 2026 Smallsoft Pty Ltd。硬件设计及技术源文件采用 CERN-OHL-P-2.0，叙述性文档采用 CC BY 4.0。按适用许可允许使用、复制、修改及商业实施，保留相应署名及声明。见[许可说明](LICENSE.md)。

本项目仅按现状提供实验性设计参考，不保证安全性、适用性或性能。Smallsoft Pty Ltd 不制造、销售、认证、认可或支持第三方制作的 Presence 产品。独立制作者及销售者负责自己的实现、测试、安全与适用合规。本说明不排除依法不可排除的责任。见[详细安全与免责声明](docs/zh/safety.md)。

## 只读档案
本仓库用于开放分享设计，不运营需要维护的开源社区。不接受 PR、Issue 或外部协作者，不承诺支持。欢迎按许可下载、Fork、修改以及独立维护自己的版本。
