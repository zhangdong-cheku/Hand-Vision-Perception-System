// ============================================================================
// Hand-Vision-Perception-System — Articulated 3D-Printed Camera Mounting Arm
// Matches the slotted adjustable overhead/wrist ESP32-S3-CAM rig
// ============================================================================

$fn = 48;

arm_len     = 140.0;
arm_w       = 18.0;
arm_t       = 8.0;
slot_count  = 6;
slot_pitch  = 16.0;
m3_bore     = 3.3;

module slotted_link(length = arm_len) {
    difference() {
        union() {
            cube([length, arm_w, arm_t]);
            translate([0, arm_w / 2, 0]) cylinder(h = arm_t, d = arm_w);
            translate([length, arm_w / 2, 0]) cylinder(h = arm_t, d = arm_w);
        }
        // Hinge pivot M3 holes at both ends
        translate([0, arm_w / 2, -1]) cylinder(h = arm_t + 2, d = m3_bore);
        translate([length, arm_w / 2, -1]) cylinder(h = arm_t + 2, d = m3_bore);
        // Weight-reduction & adjustment notches
        for (i = [1 : slot_count]) {
            x = i * slot_pitch + 8;
            if (x < length - 14) {
                translate([x, 4, -1]) cube([9, arm_w - 8, arm_t + 2]);
            }
        }
    }
}

slotted_link(140);
translate([0, 28, 0]) slotted_link(110);
