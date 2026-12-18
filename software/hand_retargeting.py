"""21-Landmark Visual Hand Pose -> 5-Finger Dexterous Hand Retargeting & Gesture Engine (v1.3.0).

Features:
  - 5-finger bend extraction (`landmarks_to_finger_angles`)
  - 2-DOF thumb palmar abduction + flexion (`compute_thumb_abduction_deg`, `landmarks_to_10ch_servos`)
  - 2-step personal open/fist hand calibration (`HandCalibration`)
  - 5-class static gesture command recognizer (`OPEN`, `FIST`, `PINCH`, `POINT`, `VICTORY`)
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import List, Optional, Sequence, Tuple

Vec3 = Tuple[float, float, float]

FINGER_LANDMARK_TRIPLETS: Tuple[Tuple[int, int, int], ...] = (
    (2, 3, 4),      # Thumb
    (5, 6, 8),      # Index
    (9, 10, 12),    # Middle
    (13, 14, 16),   # Ring
    (17, 18, 20),   # Pinky
)


@dataclass
class HandCalibration:
    open_bends_deg: List[float]
    fist_bends_deg: List[float]

    @classmethod
    def from_open_and_fist(cls, open_lm: Sequence[Vec3], fist_lm: Sequence[Vec3]) -> "HandCalibration":
        ob = [_joint_bend_deg(open_lm[a], open_lm[b], open_lm[c]) for a, b, c in FINGER_LANDMARK_TRIPLETS]
        fb = [_joint_bend_deg(fist_lm[a], fist_lm[b], fist_lm[c]) for a, b, c in FINGER_LANDMARK_TRIPLETS]
        return cls(open_bends_deg=ob, fist_bends_deg=[max(o + 30.0, f) for o, f in zip(ob, fb)])

    def save(self, path: str | Path) -> Path:
        p = Path(path)
        p.write_text(json.dumps(asdict(self), indent=2) + "\n", encoding="utf-8")
        return p

    @classmethod
    def load(cls, path: str | Path) -> "HandCalibration":
        return cls(**json.loads(Path(path).read_text(encoding="utf-8")))


def _joint_bend_deg(p_a: Vec3, p_b: Vec3, p_c: Vec3) -> float:
    """Return bend angle in [0, 180] deg where 0=straight finger and 180=fully folded."""
    v1 = (p_a[0] - p_b[0], p_a[1] - p_b[1], p_a[2] - p_b[2])
    v2 = (p_c[0] - p_b[0], p_c[1] - p_b[1], p_c[2] - p_b[2])
    n1 = math.sqrt(sum(c * c for c in v1))
    n2 = math.sqrt(sum(c * c for c in v2))
    if n1 < 1e-9 or n2 < 1e-9:
        return 0.0
    cos_ang = max(-1.0, min(1.0, sum(a * b for a, b in zip(v1, v2)) / (n1 * n2)))
    interior_deg = math.degrees(math.acos(cos_ang))
    return round(180.0 - interior_deg, 2)


def compute_thumb_abduction_deg(landmarks_21: Sequence[Vec3]) -> float:
    """Compute thumb palmar abduction/opposition angle [0..90 deg] between thumb ray (1->4) and index ray (0->5)."""
    if len(landmarks_21) != 21:
        raise ValueError("Expected 21 landmarks")
    t_vec = tuple(landmarks_21[4][k] - landmarks_21[1][k] for k in range(3))
    i_vec = tuple(landmarks_21[5][k] - landmarks_21[0][k] for k in range(3))
    nt = math.sqrt(sum(c * c for c in t_vec))
    ni = math.sqrt(sum(c * c for c in i_vec))
    if nt < 1e-9 or ni < 1e-9:
        return 30.0
    cos_a = max(-1.0, min(1.0, sum(a * b for a, b in zip(t_vec, i_vec)) / (nt * ni)))
    return round(min(90.0, math.degrees(math.acos(cos_a))), 2)


def landmarks_to_finger_angles(
    landmarks_21: Sequence[Vec3],
    calibration: Optional[HandCalibration] = None,
) -> List[float]:
    """Convert 21 3D hand landmarks into 5 dexterous-hand servo target angles [90..165 deg]."""
    if len(landmarks_21) != 21:
        raise ValueError(f"Expected 21 hand landmarks, got {len(landmarks_21)}")
    targets: List[float] = []
    for idx, (a_i, b_i, c_i) in enumerate(FINGER_LANDMARK_TRIPLETS):
        bend = _joint_bend_deg(landmarks_21[a_i], landmarks_21[b_i], landmarks_21[c_i])
        if calibration is not None:
            lo = calibration.open_bends_deg[idx]
            hi = calibration.fist_bends_deg[idx]
            ratio = max(0.0, min(1.0, (bend - lo) / max(10.0, hi - lo)))
        else:
            ratio = max(0.0, min(1.0, bend / 120.0))
        targets.append(round(90.0 + ratio * 75.0, 2))
    return targets


def landmarks_to_10ch_servos(
    landmarks_21: Sequence[Vec3],
    calibration: Optional[HandCalibration] = None,
) -> List[int]:
    """Map 21 landmarks to 10 channels with dedicated 2-DOF thumb (CH0=flexion, CH1=abduction)."""
    flex_5 = landmarks_to_finger_angles(landmarks_21, calibration=calibration)
    abd_deg = compute_thumb_abduction_deg(landmarks_21)
    ch0 = max(10, min(170, int(round(flex_5[0]))))
    ch1 = max(10, min(170, int(round(60.0 + (abd_deg / 90.0) * 90.0))))
    chs = [ch0, ch1]
    for deg in flex_5[1:]:
        a = max(10, min(170, int(round(deg))))
        b = max(10, min(170, 180 - a))
        chs.extend([a, b])
    return chs


def classify_hand_gesture(landmarks_21: Sequence[Vec3]) -> str:
    """Classify 5 static robot command gestures: OPEN, FIST, PINCH, POINT, VICTORY."""
    flex = landmarks_to_finger_angles(landmarks_21)
    pinch_dist = math.sqrt(sum((landmarks_21[4][k] - landmarks_21[8][k]) ** 2 for k in range(3)))
    palm_scale = max(1e-3, math.sqrt(sum((landmarks_21[9][k] - landmarks_21[0][k]) ** 2 for k in range(3))))
    folded = [a >= 132.0 for a in flex]
    straight = [a <= 112.0 for a in flex]

    if all(folded[1:]) and folded[0]:
        return "FIST"
    if pinch_dist / palm_scale < 0.35 and straight[2] and straight[3]:
        return "PINCH"
    if straight[1] and straight[2] and folded[3] and folded[4]:
        return "VICTORY"
    if straight[1] and folded[2] and folded[3] and folded[4]:
        return "POINT"
    return "OPEN"


def format_dexterous_hand_frame(finger_angles: Sequence[float]) -> str:
    """Build 10-channel differential serial frame compatible with dexterous_hand_v2.ino."""
    if len(finger_angles) == 10:
        return "ALL:" + ",".join(str(max(10, min(170, int(round(x))))) for x in finger_angles) + "\n"
    if len(finger_angles) != 5:
        raise ValueError("Expected 5 finger angles (or 10 explicit channel angles)")
    channels: List[str] = []
    for deg in finger_angles:
        a = max(10, min(170, int(round(deg))))
        b = max(10, min(170, 180 - a))
        channels.extend([str(a), str(b)])
    return "ALL:" + ",".join(channels) + "\n"
