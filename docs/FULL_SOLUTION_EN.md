# Hand Vision Perception System — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 约 ¥85 ~ ¥120（不含上位机电脑与被控灵巧手）
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 视觉模组 | ESP32-S3-CAM 或 USB 广角免驱摄像头 | 120度广角 OV2640/OV5640 | 1 | ¥48 | 推荐 640x480@30fps |
| 支架结构 | 3D 打印多关节开槽支架 | 哑光黑 PLA/PETG | 1套 | ¥15 | cad/parametric/camera_rig_mount.scad |
| 紧固件 | M3 手拧滚花螺母 + M3x20 螺栓 + 橡胶垫圈 | 3 组铰链 | 1套 | ¥10 | 防下垂锁紧 |
| 线材 | 柔韧编织 USB-C 数据线 | 1.5 m | 1 | ¥12 | 轻量化防拉扯 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad/parametric/camera_rig_mount.scad`](../cad/parametric/camera_rig_mount.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `哑光黑 PLA / PETG（减少反光干扰视觉）| 层高 0.20 mm | 4 层壁 | 40% 填充`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: ESP32-S3-CAM (`OV2640`/`OV5640` 120° wide-angle FOV via Wi-Fi MJPEG or USB-UVC) → PC/Edge host (MediaPipe 21-landmark inference ≥ 30 FPS) → `115200 bps` serial to `Multi-Finger-Dexterous-Manipulator`.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_hand_retargeting.py
   ```
3. Reference SDK module: [`../software/hand_retargeting.py`](../software/hand_retargeting.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 运行 `pytest tests/test_hand_retargeting.py` 全部通过（2/2）。
- [ ] 相机支架调节至 250 mm 距离锁紧后无自然下坠，画面完整覆盖五指全幅张合。
- [ ] 接入 `Multi-Finger-Dexterous-Manipulator` 验证人手张开/握拳/捏取时灵巧手低延迟跟随。
