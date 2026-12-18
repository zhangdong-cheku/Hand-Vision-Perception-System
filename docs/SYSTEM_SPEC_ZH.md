# 手部视觉感知系统 — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**手部视觉感知系统 (`Hand-Vision-Perception-System`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>software/hand_retargeting.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：双段开槽可调 3D 打印铰接相机支架（`140 mm` + `110 mm` 轻量化开槽臂 + M3 手拧锁紧铰链），支持桌面俯拍或腕部穿戴式固定，距手掌工作距离 `200~350 mm`。
- **参数化设计优化件**：[`cad/parametric/camera_rig_mount.scad`](../cad/parametric/camera_rig_mount.scad)（3D 打印多关节开槽可调式嵌入式相机支架臂（复刻硬件原型，适配 ESP32-S3-CAM / USB 微型摄像头））
- **制造与切片工艺**：哑光黑 PLA / PETG（减少反光干扰视觉）| 层高 0.20 mm | 4 层壁 | 40% 填充

## 3. 电气与供电系统规范

- **核心电控与配电**：ESP32-S3-CAM（OV2640/OV5640 广角镜头 120° FOV，Wi-Fi MJPEG 或 USB-UVC 推流）→ PC/边缘计算盒（MediaPipe Hands 21 点推理，≥ 30 FPS）→ USB 串口 `115200 bps` 驱动 `Multi-Finger-Dexterous-Manipulator`。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：输入 21 关键点 `(x, y, z)` → 向量点积弯曲角 `[0°, 120°]` → 线性映射 `[90°, 165°]` → 10 路差动帧 `ALL:a0,b0,a1,b1,a2,b2,a3,b3,a4,b4\n`。
- **核心 Python SDK**：[`software/hand_retargeting.py`](../software/hand_retargeting.py)
- **自动化验证套件**：[`tests/test_hand_retargeting.py`](../tests/test_hand_retargeting.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
