import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "software"))
from hand_retargeting import format_dexterous_hand_frame, landmarks_to_finger_angles


def _make_flat_hand():
    pts = [(0.0, 0.0, 0.0)] * 21
    # Place each finger straight along +Y
    for base in (1, 5, 9, 13, 17):
        for offset in range(4):
            pts[base + offset] = (float(base), float(offset + 1), 0.0)
    return pts


def test_flat_hand_maps_to_open():
    angles = landmarks_to_finger_angles(_make_flat_hand())
    assert angles == [90.0, 90.0, 90.0, 90.0, 90.0]
    assert format_dexterous_hand_frame(angles) == "ALL:90,90,90,90,90,90,90,90,90,90\n"


def test_bent_index_finger_increases_flexion():
    pts = _make_flat_hand()
    # Fold index tip (8) back toward MCP (5) around PIP (6)
    pts[8] = (5.0, 1.0, 0.0)
    angles = landmarks_to_finger_angles(pts)
    assert angles[1] == 165.0
    assert angles[2] == 90.0
