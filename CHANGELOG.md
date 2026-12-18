# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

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
