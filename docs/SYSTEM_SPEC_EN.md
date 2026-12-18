# Hand Vision Perception System — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Hand Vision Perception System (`Hand-Vision-Perception-System`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>software/hand_retargeting.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Dual-link slotted 3D-printed articulated camera arm (`140 mm` + `110 mm` links with M3 thumbscrew pivots) supporting desktop overhead or wrist-mounted capture at `200–350 mm` working distance.
- **Parametric CAD Add-on**: [`cad/parametric/camera_rig_mount.scad`](../cad/parametric/camera_rig_mount.scad) (3D-printed slotted articulated camera mounting arm matching the physical prototype)
- **Fabrication Profile**: `哑光黑 PLA / PETG（减少反光干扰视觉）| 层高 0.20 mm | 4 层壁 | 40% 填充`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: ESP32-S3-CAM (`OV2640`/`OV5640` 120° wide-angle FOV via Wi-Fi MJPEG or USB-UVC) → PC/Edge host (MediaPipe 21-landmark inference ≥ 30 FPS) → `115200 bps` serial to `Multi-Finger-Dexterous-Manipulator`.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: 21 `(x, y, z)` landmarks → 3D vector curl `[0°, 120°]` → servo target `[90°, 165°]` → 10-ch differential serial frame `ALL:a0,b0,...,a4,b4\n`.
- **Reference Python SDK**: [`software/hand_retargeting.py`](../software/hand_retargeting.py)
- **Automated Test Suite**: [`tests/test_hand_retargeting.py`](../tests/test_hand_retargeting.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
