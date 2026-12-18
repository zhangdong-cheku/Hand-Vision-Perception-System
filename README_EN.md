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

## Acknowledgments & Community

Thanks to **Yuxin Tian (田宇鑫)** for hardware prototyping and visual tracking development, **Prof. Dong Zhang (张冬)** for technical guidance, and all team members.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
