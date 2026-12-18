import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "software"))
from hand_retargeting import (
    HandCalibration,
    classify_hand_gesture,
    format_dexterous_hand_frame,
    landmarks_to_10ch_servos,
    landmarks_to_finger_angles,
)
from hand_tracking_demo import main as demo_main, synthesize_hand_pose


def test_straight_vs_folded_hand():
    straight = synthesize_hand_pose(0.0)
    angles_open = landmarks_to_finger_angles(straight)
    assert all(89.5 <= a <= 96.0 for a in angles_open)
    assert classify_hand_gesture(straight) == "OPEN"

    folded = synthesize_hand_pose(1.0)
    angles_fist = landmarks_to_finger_angles(folded)
    assert all(a >= 140.0 for a in angles_fist)
    assert classify_hand_gesture(folded) == "FIST"
    frame = format_dexterous_hand_frame(angles_fist)
    assert frame.startswith("ALL:") and len(frame.strip()[4:].split(",")) == 10


def test_calibration_2dof_thumb_gestures_and_dry_run(tmp_path):
    open_lm = synthesize_hand_pose(0.0)
    fist_lm = synthesize_hand_pose(1.0)
    cal = HandCalibration.from_open_and_fist(open_lm, fist_lm)
    p = cal.save(tmp_path / "user_cal.json")
    loaded = HandCalibration.load(p)
    chs = landmarks_to_10ch_servos(fist_lm, calibration=loaded)
    assert len(chs) == 10 and chs[0] >= 160

    point_lm = synthesize_hand_pose(1.0, index_open=True)
    victory_lm = synthesize_hand_pose(1.0, index_open=True, middle_open=True)
    assert classify_hand_gesture(point_lm) == "POINT"
    assert classify_hand_gesture(victory_lm) == "VICTORY"
    assert demo_main(["--dry-run", "--frames", "8"]) == 0
