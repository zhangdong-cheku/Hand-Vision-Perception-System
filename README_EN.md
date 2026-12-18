<div align="center">

# Hand Vision Perception System

**Open-Source Visual Hand Pose Perception & Contactless Interaction System**  
3D-Printed Adjustable Embedded Camera Rig · Real-Time Hand Keypoint Tracking · Dexterous Hand Teleoperation & Human-Robot Collaboration

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-Hardware%20Demo%20%26%20Iterating-2563eb.svg)](#system-pipeline)
[![Companion](https://img.shields.io/badge/Companion-Multi--Finger%20Dexterous%20Hand-0f766e.svg)](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/手部视觉感知系统.jpg" alt="Hand Vision Perception System Camera Rig" width="640"/>
</p>

## Overview

**Hand-Vision-Perception-System** is an open-source visual hand pose estimation and gesture interaction prototype by **MOOC2.AI · ZhangGong Garage** under the **[MIT License](./LICENSE)**.

Pairing a lightweight 3D-printed articulated camera mounting rig with an embedded camera module, it captures hand keypoints, finger flexion angles, and 3D gestures in real time—enabling glove-free visual teleoperation for [`Multi-Finger-Dexterous-Manipulator`](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) and contactless human-robot interaction.

<p align="center">
  <img src="./pictures/手部视觉感知系统.gif" alt="Real-Time Hand Tracking Demo" width="460"/>
</p>

---

## System Pipeline

```mermaid
flowchart LR
    CAM["Embedded Camera Rig<br/>3D-Printed Articulated Mount"] -->|Live Frames| ALGO["Hand Pose Estimation<br/>Keypoints / Joint Angles / Gestures"]
    ALGO -->|Retargeting| OUT1["Dexterous Hand Teleop<br/>Multi-Finger-Dexterous-Manipulator"]
    ALGO -->|Contactless Commands| OUT2["HRI / Smart Terminals / XR"]
```

---

## Target Application Matrix

| Domain | Use Cases | Core Requirements |
|---|---|---|
| **Industrial & Cobots** | Gesture-based assembly teaching, PPE compliance checks, safe HRI start/stop | Lighting/occlusion robustness, mm-level precision |
| **Embodied AI Teleop** | Glove-free retargeting to 5-finger robotic hands for imitation learning datasets | Low-latency frame rate, smooth joint angles |
| **Consumer & XR** | Contactless touch-screen & smart-home control, natural VR/AR hand manipulation | Lightweight edge inference |
| **Healthcare & Public** | Sterile surgical UI control, post-injury ROM rehab assessment, sign-language translation | Reliable contactless tracking |

---

## Repository Status

The repository currently showcases the physical camera rig and live tracking demo (`pictures/`). The 3D-printed mount CAD files and vision retargeting source code are being packaged for upcoming commits.

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad/parametric/camera_rig_mount.scad`](./cad/parametric/camera_rig_mount.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`software/hand_retargeting.py`](./software/hand_retargeting.py) · [`tests/test_hand_retargeting.py`](./tests/test_hand_retargeting.py) | Run `pytest -v tests/test_hand_retargeting.py` |

---

## Acknowledgments & Community

Thanks to **Yuxin Tian (田宇鑫)** for hardware prototyping and visual tracking development, **Prof. Dong Zhang (张冬)** for technical guidance, and all team members.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `97.2%` (Overall `98.1%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/hand_vision_rig_aiscad_sim.gif" alt="Hand-Vision-Perception-System AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`26` parts / `18,846` triangles) | 26-part vision retargeting rig (6061 baseplate, grooved 2020 T-slot portal, **2-axis pan-tilt stereo RGB-D camera bar**, **active-wrist 10-phalanx coupled 5-finger target hand**) + active camera tracking & 5-class MediaPipe gesture timeline |
| **Simulation Maturity** | **`97.2%`** (`Rapier3D`, `27/34` active nodes) | Overall Maturity **`98.1%`** (zero solver stall, 28-frame live-recorded HQ GIF `644.9 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz`](./aiscad/Hand_Vision_Rig_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/camera_rig_mount.scadz`](./aiscad/camera_rig_mount.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad/parametric/camera_rig_mount.scadz`](./cad/parametric/camera_rig_mount.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->
