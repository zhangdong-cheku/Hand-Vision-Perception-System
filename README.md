<div align="center">

# Hand Vision Perception System

**开源手部视觉感知与无接触人机交互系统**  
3D 打印可调式嵌入式相机支架 · 实时手部姿态与动作捕捉 · 面向灵巧手遥操作与多场景人机协作

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Hardware%20Demo%20%26%20Iterating-2563eb.svg)](#系统链路架构)
[![Companion](https://img.shields.io/badge/Companion-Multi--Finger%20Dexterous%20Hand-0f766e.svg)](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/手部视觉感知系统.jpg" alt="手部视觉感知系统硬件采集支架" width="640"/>
</p>

## 项目简介

**Hand-Vision-Perception-System（手部视觉感知系统）** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的手部视觉姿态捕捉与无接触交互原型项目（基于 **MIT 协议** 开源）。

系统通过 **轻量化 3D 打印多关节可调相机支架 + 嵌入式微型视觉模组** 对人手关键点姿态、手指开合动作与空间位置进行实时捕捉与算法解析，可用于驱动 [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) 等灵巧操作手实现视觉遥操作映射，或面向无接触人机协作交互场景。

<p align="center">
  <img src="./pictures/手部视觉感知系统.gif" alt="手部视觉感知系统实时追踪演示" width="460"/>
</p>

---

## 系统链路架构

```mermaid
flowchart LR
    CAM["嵌入式视觉采集支架<br/>3D 打印多关节支架 + 相机模组"] -->|实时图像帧| ALGO["视觉姿态解析<br/>手部关键点 / 关节角 / 手势识别"]
    ALGO -->|角度映射与滤波| OUT1["灵巧手遥操作<br/>Multi-Finger-Dexterous-Manipulator"]
    ALGO -->|无接触交互指令| OUT2["人机协作 / 智能终端 / VR-AR 交互"]
```

---

## 核心应用场景矩阵

| 应用领域 | 典型场景 | 核心技术指标 |
|---|---|---|
| **工业制造与协作机器人** | 精密装配手势示教、高危作业防护合规检测、人机协作手势启停 | 抗油污/强光干扰、毫米级姿态精度 |
| **具身智能与灵巧手映射** | 无穿戴式视觉遥操作驱动五指灵巧手，低成本采集灵巧操作示范数据 | 低延迟实时帧率、手指关节角连续映射 |
| **消费电子与 XR 交互** | 隔空手势控屏、智能家居免触控联动、VR/AR 虚拟抓取与交互 | 轻量化部署、自然零学习成本 |
| **医疗康复与公共服务** | 无菌手术室免接触控制、术后手部关节活动度康复评估、手语实时翻译 | 高稳定性、卫生无接触交互 |

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `22` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/hand_vision_rig_aiscad_sim.gif" alt="Hand-Vision-Perception-System AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/camera_rig_mount.scadz`](./aiscad/camera_rig_mount.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad/parametric/camera_rig_mount.scadz`](./cad/parametric/camera_rig_mount.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 新增端到端视觉手部追踪程序 [`software/hand_tracking_demo.py`](./software/hand_tracking_demo.py)：支持 USB 摄像头 / ESP32-CAM MJPEG 流 + MediaPipe 21 关键点实时串口驱动灵巧手，并支持无摄像头 `--dry-run` 合成演示。
- 升级 [`software/hand_retargeting.py`](./software/hand_retargeting.py)：新增 **拇指双自由度（外展 + 屈曲）映射**、**张开/握拳两步个人手型标定 (`HandCalibration`)** 与 **5 类静态手势指令识别 (`OPEN/FIST/PINCH/POINT/VICTORY`)**。
- 编译导出 2020 铝型材相机云台支架打印件 [`cad/stl/camera_rig_mount.stl`](./cad/stl/camera_rig_mount.stl)。

---
<!-- AISCAD_SECTION_END -->

## 目录结构与开源进度

```text
Hand-Vision-Perception-System/
├── pictures/
│   ├── 手部视觉感知系统.jpg    # 3D 打印相机支架与嵌入式模组实物图
│   └── 手部视觉感知系统.gif    # 实时手部追踪效果演示
├── QQ群/
│   └── QQ群.png               # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                    # MIT 开源许可证
```

> [!NOTE]
> 当前仓库已公开硬件原型展示图与动态追踪效果，3D 打印相机支架 STL/STEP 模型与视觉识别/串口映射代码正在整理完善并将陆续开源上传。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad/parametric/camera_rig_mount.scad`](./cad/parametric/camera_rig_mount.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`software/hand_retargeting.py`](./software/hand_retargeting.py) · [`tests/test_hand_retargeting.py`](./tests/test_hand_retargeting.py) | 运行 `pytest -v tests/test_hand_retargeting.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 感知与遥操作 | **[Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System)** | **本项目**：手部视觉姿态感知与无接触人机交互系统 |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手（推荐与本视觉系统配对联调） |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 低成本 3D 打印六自由度关节式机械臂 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 致谢与社区

感谢项目组成员 **田宇鑫** 在硬件原型搭建与视觉追踪数据处理中的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
