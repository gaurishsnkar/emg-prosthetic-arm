# Assembly Guide

This guide describes a practical assembly order for the prosthetic-hand
prototype.

## 1. Prepare 3D Printed Parts

Print and inspect the CAD files in:

```text
hardware/cad/
```

Recommended checks:

- remove support material
- smooth hinge/contact areas
- verify finger joints move freely
- check servo holder fit
- check forearm cover alignment
- avoid forcing tight joints, because servos can stall under excess friction

## 2. Dry-Fit Mechanical Parts

Before installing electronics:

1. Fit the hand body and finger parts.
2. Check each finger's range of motion manually.
3. Fit the servo holder.
4. Route tendon paths or linkage paths.
5. Confirm the forearm section has enough space for wiring.

## 3. Install Servos

1. Mount each servo in the holder.
2. Attach servo horns.
3. Keep servo horns removable until calibration is complete.
4. Route signal wires away from moving parts.
5. Label each servo wire: thumb, index, middle, ring, pinky.

## 4. Calibrate Servo Centers

Before tying tendons or fixing linkages:

1. Upload a simple servo-centering sketch.
2. Move each servo to its neutral angle.
3. Attach servo horns at the neutral mechanical position.
4. Record safe open and closed angles for each finger.

Suggested starting angles:

| Finger State | Angle |
| --- | --- |
| Open | 0-30 degrees |
| Neutral | 90 degrees |
| Closed | 150-180 degrees |

These values must be adjusted for the actual mechanical build.

## 5. Attach Tendons Or Linkages

1. Attach the tendon to the fingertip or designed pull point.
2. Route it through the finger path.
3. Attach it to the servo horn.
4. Keep slight tension while the finger is open.
5. Test movement slowly.

Avoid over-tightening. Too much tension can burn servos, break printed parts,
or cause the ESP32 to reset due to current spikes.

## 6. Electronics Placement

Suggested placement:

- ESP32 inside or above the forearm section
- servo power wiring along the forearm
- EMG sensor wires separated from servo power wires
- USB port accessible for firmware upload
- power switch accessible if used

## 7. Integration Test

Run the system in this order:

1. EMG sensor only: verify analog values in Serial Monitor.
2. Servos only: verify each finger moves safely.
3. Model only: verify TFLite inference runs.
4. Model plus servos: use single-sensor prototype mode first.
5. Full pipeline: live EMG to feature extraction to model to servo movement.

## 8. Final Demo Checklist

- all wiring secured
- common ground connected
- servos powered externally
- finger angles calibrated
- firmware constants match model shape
- class `0` ignored
- all gestures tested
- demo video recorded
