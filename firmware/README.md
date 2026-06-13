# Embedded Deployment

This folder contains the ESP32 firmware for running the quantized TFLite model
and controlling servo-driven prosthetic fingers.

## Current Status

Embedded deployment is complete as a firmware and documentation milestone.

Completed:

- ESP32 firmware updated for the verified TFLite model shape
- 64-feature input pipeline added
- 8-class output handling added
- class `0` handled as unmarked data and ignored
- live EMG window capture scaffold added
- per-channel normalization added
- embedded feature extraction added
- TFLite inference flow added
- servo gesture mapping added
- model header symbol mismatch fixed

Pending hardware validation:

- compile and upload the sketch in Arduino IDE
- confirm Serial Monitor prints `Input elements: 64` and `Output elements: 8`
- test with the ESP32 and EMG sensor
- calibrate servo angles on the physical prosthetic hand
- validate live EMG prediction accuracy

In short: the embedded deployment code is ready for board testing, but the
physical ESP32/EMG/servo validation is still left.

## Firmware Location

```text
firmware/esp32_tflite_prosthetic/C_file.ino
```

Required model header:

```text
firmware/esp32_tflite_prosthetic/model_quant.h
```

## Verified Model Shape

The current quantized model expects:

```text
input:  [1, 64]
output: [1, 8]
```

The 64 input values are:

```text
8 EMG channels x 8 features per channel
```

Feature order per channel:

```text
mean, rms, std, var, mav, zcr, ssc, wamp
```

Output classes:

| Class | Meaning | Firmware Behavior |
| --- | --- | --- |
| 0 | Unmarked data | ignored |
| 1 | Rest | rest/open pose |
| 2 | Fist | close all fingers |
| 3 | Wrist flexion | flexion pose |
| 4 | Wrist extension | extension pose |
| 5 | Radial deviation | radial pose |
| 6 | Ulnar deviation | ulnar pose |
| 7 | Extended palm | open palm pose |

## Current Firmware Behavior

The sketch now:

1. captures a 250-sample EMG window
2. normalizes each channel in the window
3. extracts 64 time-domain features
4. copies the feature vector into the TFLite input tensor
5. runs inference
6. ignores class `0`
7. maps classes `1..7` to servo poses

## Single-Sensor Prototype Mode

The original dataset uses 8 EMG channels. Many low-cost prototypes start with
only one EMG sensor module.

The sketch includes:

```cpp
constexpr bool kUseSingleSensorPrototype = true;
```

When this is `true`, the single EMG signal on GPIO 34 is copied into all 8
model channels. This is useful for testing firmware flow, tensor inference, and
servo movement, but it is not a final accuracy setup.

For a true 8-channel EMG front end:

1. set `kUseSingleSensorPrototype` to `false`
2. update `kEmgPins`
3. connect all 8 analog channels
4. retest feature extraction and predictions

## Upload Checklist

- Install ESP32 board support in Arduino IDE.
- Install TensorFlow Lite Micro compatible with your ESP32 setup.
- Install a servo library compatible with your board.
- Keep `model_quant.h` beside the `.ino` file.
- Select the correct ESP32 board and port.
- Use an external 5V servo supply.
- Connect ESP32 GND, EMG GND, and servo supply GND together.

## Serial Monitor Checks

Use 115200 baud.

Expected startup messages:

```text
Starting EMG prosthetic hand firmware
Input elements: 64
Output elements: 8
```

During loop execution, the sketch prints all class scores and the predicted
class.

## Servo Calibration

The pose arrays in the sketch are starting values only:

```cpp
kPoseRest
kPoseFist
kPoseFlexion
kPoseExtension
kPoseRadial
kPoseUlnar
kPosePalm
kPoseSafe
```

After assembling the hand, tune these values so fingers do not over-pull,
stall, or collide with printed parts.

## Remaining Embedded Work

- Add stronger real-time filtering on ESP32 or retrain using the exact embedded
  preprocessing path.
- Validate with real EMG signals.
- Replace single-sensor prototype mode with true 8-channel input or retrain the
  model for the actual sensor count.
- Measure latency from EMG capture to servo movement.
