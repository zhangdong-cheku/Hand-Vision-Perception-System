"""End-to-End Camera / ESP32-CAM MJPEG -> MediaPipe Hands -> Dexterous Hand Serial Demo (v1.3.0).

Supports:
  - Live USB webcam (`--source 0`) or ESP32-CAM stream (`--source http://192.168.4.1:81/stream`)
  - Hardware-free synthetic wave & gesture simulation (`--dry-run --frames 20`)
  - Optional `--serial-port COM5` streaming directly to `dexterous_hand_v2.ino` @ 115200 bps
"""

from __future__ import annotations

import argparse
import math
import sys
from typing import List, Optional, Tuple

from hand_retargeting import (
    HandCalibration,
    Vec3,
    classify_hand_gesture,
    format_dexterous_hand_frame,
    landmarks_to_10ch_servos,
)


def synthesize_hand_pose(curl_0_to_1: float, index_open: bool = False, middle_open: bool = False) -> List[Vec3]:
    """Generate an anatomically consistent 21-landmark hand pose for `--dry-run` & calibration tests."""
    pts: List[Vec3] = [(0.0, 0.0, 0.0)] * 21
    finger_x = [-0.04, -0.02, 0.0, 0.02, 0.04]
    chains = [(1, 2, 3, 4), (5, 6, 7, 8), (9, 10, 11, 12), (13, 14, 15, 16), (17, 18, 19, 20)]
    for f_idx, chain in enumerate(chains):
        c = float(curl_0_to_1)
        if f_idx == 1 and index_open:
            c = 0.0
        if f_idx == 2 and middle_open:
            c = 0.0
        x = finger_x[f_idx]
        theta = c * 2.35  # up to ~135 deg bend
        pts[chain[0]] = (x, 0.03, 0.0)
        pts[chain[1]] = (x, 0.06, 0.0)
        pts[chain[2]] = (x, 0.06 + 0.03 * math.cos(theta), 0.03 * math.sin(theta))
        pts[chain[3]] = (x, 0.06 + 0.03 * math.cos(theta) + 0.025 * math.cos(1.6 * theta), 0.03 * math.sin(theta) + 0.025 * math.sin(1.6 * theta))
    return pts


def run_dry_demo(frames: int = 12) -> List[Tuple[str, str]]:
    cal = HandCalibration.from_open_and_fist(synthesize_hand_pose(0.0), synthesize_hand_pose(1.0))
    results: List[Tuple[str, str]] = []
    for k in range(frames):
        phase = 0.5 * (1.0 - math.cos(2.0 * math.pi * k / max(1, frames)))
        lm = synthesize_hand_pose(phase)
        gesture = classify_hand_gesture(lm)
        chs = landmarks_to_10ch_servos(lm, calibration=cal)
        tx = format_dexterous_hand_frame(chs).strip()
        results.append((gesture, tx))
        print(f"[Frame {k:02d}] gesture={gesture:<7} -> {tx}")
    return results


def run_live_camera(source: str, serial_port: Optional[str], cal_path: Optional[str]) -> int:
    try:
        import cv2  # type: ignore
        import mediapipe as mp  # type: ignore
    except ImportError as exc:
        print(f"OpenCV / MediaPipe not installed ({exc}); use --dry-run for synthetic verification.")
        return 1

    ser = None
    if serial_port:
        import serial  # type: ignore
        ser = serial.Serial(serial_port, 115200, timeout=0.05)

    cal = HandCalibration.load(cal_path) if cal_path else None
    cap = cv2.VideoCapture(int(source) if source.isdigit() else source)
    hands = mp.solutions.hands.Hands(max_num_hands=1, min_detection_confidence=0.65, min_tracking_confidence=0.65)
    try:
        while cap.isOpened():
            ok, bgr = cap.read()
            if not ok:
                break
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            res = hands.process(rgb)
            if res.multi_hand_landmarks:
                hl = res.multi_hand_landmarks[0].landmark
                lm21: List[Vec3] = [(p.x, p.y, p.z) for p in hl]
                gesture = classify_hand_gesture(lm21)
                frame = format_dexterous_hand_frame(landmarks_to_10ch_servos(lm21, calibration=cal))
                if ser is not None:
                    ser.write(frame.encode("utf-8"))
                cv2.putText(bgr, f"{gesture} | {frame.strip()}", (12, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 120), 2)
            cv2.imshow("Hand-Vision-Perception-System v1.3.0", bgr)
            if (cv2.waitKey(1) & 0xFF) == 27:
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        if ser is not None:
            ser.close()
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Visual Hand Tracking -> 10-Servo Dexterous Hand Retargeting")
    ap.add_argument("--source", default="0", help="Webcam index ('0') or ESP32-CAM MJPEG URL")
    ap.add_argument("--serial-port", default=None, help="Optional serial port to dexterous_hand_v2.ino")
    ap.add_argument("--calibration", default=None, help="Path to user calibration JSON")
    ap.add_argument("--dry-run", action="store_true", help="Run synthetic 21-landmark tracking pipeline")
    ap.add_argument("--frames", type=int, default=12, help="Number of dry-run frames")
    args = ap.parse_args(argv)
    if args.dry_run:
        run_dry_demo(args.frames)
        return 0
    return run_live_camera(args.source, args.serial_port, args.calibration)


if __name__ == "__main__":
    sys.exit(main())
