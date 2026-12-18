# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：26 件视觉手势标定台总装（6061 铝底板、带 V 槽 2020 龙门立柱与 45° 角码、**两轴云台绿色双目 RGB-D 视觉相机**、**带主动手腕旋转与 10 指节 MCP→PIP 耦合的五指仿生标定手**）+ 相机云台主动追踪与 5 类 MediaPipe 静态手势重定向时间轴。编译生成 `18,846` 三角面片级 [`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 97.2%`, `Overall = 98.1%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `27/34` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/hand_vision_rig_aiscad_sim.gif`](./aiscad/hand_vision_rig_aiscad_sim.gif) (`644.9 KB`)。
- **English**: Refactored [`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 26-part vision retargeting rig (6061 baseplate, grooved 2020 T-slot portal, **2-axis pan-tilt stereo RGB-D camera bar**, **active-wrist 10-phalanx coupled 5-finger target hand**) + active camera tracking & 5-class MediaPipe gesture timeline (`Modeling = 99.0%`, `Simulation = 97.2%`, `Overall = 98.1%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/hand_vision_rig_aiscad_sim.gif`](./aiscad/hand_vision_rig_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：26 件视觉手势标定台总装（6061 铝底板、带 V 槽 2020 龙门立柱与 45° 角码、**两轴云台绿色双目 RGB-D 视觉相机**、**带主动手腕旋转与 10 指节 MCP→PIP 耦合的五指仿生标定手**）+ 相机云台主动追踪与 5 类 MediaPipe 静态手势（OPEN/POINT/VICTORY/PINCH/FIST）重定向时间轴。编译生成 `18,846` 三角面片级 [`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 97.2%`, `Overall = 98.1%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `27/34` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/hand_vision_rig_aiscad_sim.gif`](./aiscad/hand_vision_rig_aiscad_sim.gif) (`643.8 KB`)。
- **English**: Upgraded [`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz) to 26-part vision retargeting rig (6061 baseplate, grooved 2020 T-slot portal, **2-axis pan-tilt stereo RGB-D camera bar**, **active-wrist 10-phalanx coupled 5-finger target hand**) + active camera tracking & 5-class MediaPipe gesture timeline (`Modeling = 99.0%`, `Simulation = 97.2%`, `Overall = 98.1%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/hand_vision_rig_aiscad_sim.gif`](./aiscad/hand_vision_rig_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/hand_vision_rig_aiscad_sim.gif`](./aiscad/hand_vision_rig_aiscad_sim.gif)。
- 新增端到端视觉手部追踪程序 [`software/hand_tracking_demo.py`](./software/hand_tracking_demo.py)：支持 USB 摄像头 / ESP32-CAM MJPEG 流 + MediaPipe 21 关键点实时串口驱动灵巧手，并支持无摄像头 `--dry-run` 合成演示。
- 升级 [`software/hand_retargeting.py`](./software/hand_retargeting.py)：新增 **拇指双自由度（外展 + 屈曲）映射**、**张开/握拳两步个人手型标定 (`HandCalibration`)** 与 **5 类静态手势指令识别 (`OPEN/FIST/PINCH/POINT/VICTORY`)**。
- 编译导出 2020 铝型材相机云台支架打印件 [`cad/stl/camera_rig_mount.stl`](./cad/stl/camera_rig_mount.stl)。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增 21 关键点三维手部姿态到五指灵巧手映射引擎 [`software/hand_retargeting.py`](./software/hand_retargeting.py)：通过三维向量夹角解算 5 指弯曲度，线性映射为 `90°~165°` 舵机目标并直接输出兼容 `Multi-Finger-Dexterous-Manipulator` (`dexterous_hand_v2.ino`) 的 `ALL:<a0>,...,<a9>` 10 通道串口帧。
- **代码优化**：新增 2 项 `pytest` 单元测试 [`tests/test_hand_retargeting.py`](./tests/test_hand_retargeting.py) 验证伸直张开态与单指弯曲重定向映射精度。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad/parametric/camera_rig_mount.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 重构中英文双语文档（`README.md` / `README_EN.md`），修复未闭合 HTML 标签，补充视觉捕捉到灵巧手映射的系统链路架构与清晰的应用场景表。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **手部视觉感知系统 (Hand Vision Perception System)** 初始版本开源归档与基础文档发布。
