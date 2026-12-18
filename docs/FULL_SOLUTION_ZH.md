# 手部视觉感知系统 — 完整项目全套实施方案（从零复刻到联调验收）

[English Full Solution](./FULL_SOLUTION_EN.md) | [中文系统说明](./SYSTEM_SPEC_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [机读 BOM.csv](../bom/BOM.csv)

---

## 阶段一：物料采购与预算清单

- **整套预估预算**：约 ¥85 ~ ¥120（不含上位机电脑与被控灵巧手）
- **可导入采购软件的机读清单**：[`../bom/BOM.csv`](../bom/BOM.csv)

| 类别 | 器件名称 | 规格型号 | 数量 | 参考单价 | 备注 |
|---|---|---|---:|---:|---|
| 视觉模组 | ESP32-S3-CAM 或 USB 广角免驱摄像头 | 120度广角 OV2640/OV5640 | 1 | ¥48 | 推荐 640x480@30fps |
| 支架结构 | 3D 打印多关节开槽支架 | 哑光黑 PLA/PETG | 1套 | ¥15 | cad/parametric/camera_rig_mount.scad |
| 紧固件 | M3 手拧滚花螺母 + M3x20 螺栓 + 橡胶垫圈 | 3 组铰链 | 1套 | ¥10 | 防下垂锁紧 |
| 线材 | 柔韧编织 USB-C 数据线 | 1.5 m | 1 | ¥12 | 轻量化防拉扯 |

---

## 阶段二：3D 打印、机加工与参数化定制

1. **原始 CAD 加工**：使用仓库现有 SolidWorks / `.STEP` / `.STL` / `.3MF` 文件切片或委托机加工。
2. **参数化增强件**：在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 或 OpenSCAD 中打开 [`../cad/parametric/camera_rig_mount.scad`](../cad/parametric/camera_rig_mount.scad)，按实测打印机公差微调并导出 `.STL` 打印。
3. **推荐打印工艺**：`哑光黑 PLA / PETG（减少反光干扰视觉）| 层高 0.20 mm | 4 层壁 | 40% 填充`

---

## 阶段三：机械装配与润滑动调

1. 核对全部轴承、热熔铜螺母、销轴与紧固件数量，先用烙铁（`240°C~260°C`）垂直压入所有热熔螺母并冷却定型。
2. 涉及舵机类关节，**严禁在未上电归中前紧固摇臂**；涉及摆线/齿轮类关节，合盖前务必在齿面和滚子处均匀涂抹低黏度润滑脂（虎头 0#）。
3. 机械总装完成后先手动盘动各自由度，确认全程顺滑无干涉后再接入电机动力。

---

## 阶段四：电气接线与分级上电检查

- **电控方案**：ESP32-S3-CAM（OV2640/OV5640 广角镜头 120° FOV，Wi-Fi MJPEG 或 USB-UVC 推流）→ PC/边缘计算盒（MediaPipe Hands 21 点推理，≥ 30 FPS）→ USB 串口 `115200 bps` 驱动 `Multi-Finger-Dexterous-Manipulator`。
- **分级上电准则**：
  1. 断电状态下使用万用表蜂鸣档确认主电源正负极无短路。
  2. 先仅给主控板 USB 供电，烧录固件并确认串口/传感器读数正常。
  3. 再接入经限流设置的动力电源，空载低速验证每个执行器旋转方向与软限位。

---

## 阶段五：固件烧录、Python SDK 部署与自动化测试

1. 按仓库主 [README.md](../README.md) 及子目录固件说明烧录对应下位机程序（所有 Wi-Fi 凭据与设备 ID 已脱敏为占位符，请按实际环境填写）。
2. 安装 Python 依赖并执行离线回归单元测试：
   ```bash
   python -m pytest -v tests/test_hand_retargeting.py
   ```
3. 核心 SDK 入口：[`../software/hand_retargeting.py`](../software/hand_retargeting.py)

---

## 阶段六：整机联调验收清单（Acceptance Checklist）

- [ ] 运行 `pytest tests/test_hand_retargeting.py` 全部通过（2/2）。
- [ ] 相机支架调节至 250 mm 距离锁紧后无自然下坠，画面完整覆盖五指全幅张合。
- [ ] 接入 `Multi-Finger-Dexterous-Manipulator` 验证人手张开/握拳/捏取时灵巧手低延迟跟随。

---

## 阶段七：开源平台维护与同步发布

完成二次开发或硬件改版后，可参考工作区根目录的 `OPEN_SOURCE_PUBLISH_GUIDE.md` 或使用标准 Git 工作流同步至 GitHub / Gitee / GitCode（务必确保不提交 `~$*` 锁文件、`__pycache__` 及个人 Wi-Fi 密码）。
