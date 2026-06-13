# Wiring Guide

This wiring guide is for the ESP32-based prototype.

## Important Safety Notes

- Use an external 5V supply for servos.
- Do not power multiple servos from the ESP32 5V pin.
- Connect all grounds together: ESP32 GND, EMG sensor GND, and servo supply GND.
- Test one servo first before connecting all fingers.
- Keep EMG signal wires away from high-current servo wires when possible.

## Suggested Pin Mapping

| Device | ESP32 Pin | Notes |
| --- | --- | --- |
| EMG signal output | GPIO 34 or GPIO 35 | Analog input preferred |
| EMG VCC | 3.3V or 5V | Depends on the EMG sensor module |
| EMG GND | GND | Must share ground with ESP32 |
| Thumb servo signal | GPIO 13 | PWM-capable pin |
| Index servo signal | GPIO 12 | PWM-capable pin |
| Middle servo signal | GPIO 14 | PWM-capable pin |
| Ring servo signal | GPIO 27 | PWM-capable pin |
| Pinky servo signal | GPIO 26 | PWM-capable pin |
| Servo VCC | External 5V | Use separate supply |
| Servo GND | External GND + ESP32 GND | Common ground is required |

## Servo Wiring

Most hobby servos use:

| Wire | Meaning |
| --- | --- |
| Brown/Black | Ground |
| Red | 5V power |
| Orange/Yellow/White | Signal |

Connect only the signal wire to ESP32 GPIO. Power the servo from the external
5V supply.

## EMG Sensor Wiring

Typical EMG module wiring:

| EMG Pin | Connection |
| --- | --- |
| VCC | Sensor-rated supply voltage |
| GND | ESP32 GND |
| SIG/OUT | ESP32 analog input |

Check the exact EMG sensor datasheet before wiring, because sensor supply
voltage and output range can vary.

## Test Order

1. Upload a simple serial analog-read sketch and verify EMG readings.
2. Upload a single-servo sweep sketch and verify servo power stability.
3. Test all servos one at a time.
4. Test all servos together without mechanical load.
5. Attach tendons/linkages and calibrate finger angles.
6. Run the ML firmware after the electrical and mechanical tests pass.

## Firmware Shape Check

The saved TFLite model expects:

```text
INPUT_FEATURE_COUNT = 64
NUM_CLASSES = 8
```

The firmware has been updated around these values. During testing, confirm the
Serial Monitor prints:

```text
Input elements: 64
Output elements: 8
```

The firmware should ignore class `0` because it represents unmarked data.
