# Hardware Components

This file lists the main hardware required for the EMG-controlled prosthetic
hand prototype.

## Control Electronics

| Component | Purpose | Notes |
| --- | --- | --- |
| ESP32 development board | Main embedded controller | Runs firmware, TFLite inference, and servo commands |
| EMG sensor module | Reads muscle activity | Output connects to ESP32 analog input |
| Jumper wires | Electrical connections | Use secure connections for signal and power |
| Breadboard or perfboard | Prototyping | Useful before soldering final wiring |

## Actuation

| Component | Purpose | Notes |
| --- | --- | --- |
| Servo motors | Finger movement | One servo per finger is the preferred setup |
| External 5V supply | Servo power | Do not power all servos directly from ESP32 |
| Tendon wire / fishing line / nylon cord | Finger actuation | Connects servo horn to finger mechanism |
| Elastic return / spring mechanism | Finger reopening | Depends on mechanical design |

## Mechanical Parts

CAD files are stored in:

```text
hardware/cad/
```

Included STL parts:

| File | Likely Use |
| --- | --- |
| `hand5.stl` | Main hand body |
| `hand5thumb3.stl` | Thumb component |
| `fingerdesign-all-2.stl` | Finger components |
| `servo-hold-1.stl` | Servo holder |
| `forearm9-1-1.stl` | Forearm section |
| `forarm-9-2-1.stl` | Forearm part |
| `forarm-9-2-cover-1.stl` | Forearm cover |
| `forarm-9-3-2.stl` | Forearm part |
| `bicep-p1.stl`, `bicep-p2.stl` | Upper arm parts |
| `shoulder-pc1-1.stl`, `shoulder-pc2-1.stl` | Shoulder connector parts |
| `e5p1.stl`, `e5p2.stl` | Extra mechanical parts |

## Recommended Tools

- 3D printer
- screwdriver set
- soldering iron
- wire stripper
- multimeter
- hot glue or mechanical fasteners
- Arduino IDE
- USB cable for ESP32

## Power Notes

Servos can draw high current, especially under load. Use a separate 5V power
supply for servos and connect its ground to ESP32 ground. A weak or unstable
power supply can cause ESP32 resets and unpredictable servo movement.
