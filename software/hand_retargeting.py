"""21-Landmark Visual Hand Pose -> 5-Finger Dexterous Hand Retargeting Engine.

Computes normalized finger curl angles from 21 standard hand keypoints (compatible
with MediaPipe / OpenPose / embedded vision pipelines) and serializes frames for
`Multi-Finger-Dexterous-Manipulator` (`ALL:<a0>,...,<a9>`).
"""

from __future__ import annotations

import math
from typing import List, Sequence, Tuple

Vec3 = Tuple[float, float, float]

# Standard 21-landmark triplets (MCP, PIP, TIP) per finger
FINGER_LANDMARK_TRIPLETS: Tuple[Tuple[int, int, int], ...] = (
    (2, 3, 4),      # Thumb
    (5, 6, 8),      # Index
    (9, 10, 12),    # Middle
    (13, 14, 16),   # Ring
    (17, 18, 20),   # Pinky
)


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


def landmarks_to_finger_angles(landmarks_21: Sequence[Vec3]) -> List[float]:
    """Convert 21 3D hand landmarks into 5 dexterous-hand servo target angles [90..165 deg]."""
    if len(landmarks_21) != 21:
        raise ValueError(f"Expected 21 hand landmarks, got {len(landmarks_21)}")
    targets: List[float] = []
    for a_i, b_i, c_i in FINGER_LANDMARK_TRIPLETS:
        bend = _joint_bend_deg(landmarks_21[a_i], landmarks_21[b_i], landmarks_21[c_i])
        # Map 0..120 deg human bend linearly into 90..165 deg MG90S flexion command
        ratio = max(0.0, min(1.0, bend / 120.0))
        targets.append(round(90.0 + ratio * 75.0, 2))
    return targets


def format_dexterous_hand_frame(finger_angles: Sequence[float]) -> str:
    """Build 10-channel differential serial frame compatible with dexterous_hand_v2.ino."""
    if len(finger_angles) != 5:
        raise ValueError("Expected 5 finger angles")
    channels: List[str] = []
    for deg in finger_angles:
        a = max(10, min(170, int(round(deg))))
        b = max(10, min(170, 180 - a))
        channels.extend([str(a), str(b)])
    return "ALL:" + ",".join(channels) + "\n"
