# Research Summary

This folder contains papers and references used to understand EMG signal
processing, gesture classification, prosthetic-hand control, and low-cost
robotic prosthetic design.

## Main Research Themes

### EMG Signal Acquisition

Surface EMG records electrical activity produced by muscle contractions. For
prosthetic control, EMG signals are commonly collected from the forearm because
hand and wrist gestures activate distinguishable muscle groups.

Important practical points:

- EMG signals are noisy and low amplitude.
- Electrode placement strongly affects signal quality.
- Power-line interference must be reduced.
- Real-time systems need stable preprocessing and fast inference.

### Signal Processing

Common preprocessing steps include:

- band-pass filtering to keep useful EMG frequency content
- notch filtering to remove power-line noise
- normalization to reduce scale differences
- segmentation into fixed-size windows

This project uses:

- 20-450 Hz band-pass filtering
- 50 Hz notch filtering
- min-max normalization
- 250-sample windows with overlap

### Feature Extraction

Many EMG gesture-recognition systems use time-domain features because they are
computationally lighter than deep raw-signal models and easier to deploy on
microcontrollers.

Features used in this project:

- mean
- RMS
- standard deviation
- variance
- mean absolute value
- zero crossing rate
- slope sign changes
- Willison amplitude

### Machine Learning

The project explores classical ML and neural-network deployment:

- Random Forest for strong offline baseline performance
- MLP neural network for TensorFlow Lite deployment
- TFLite quantization for embedded use

### Prosthetic Hand Design

The mechanical side focuses on a servo-actuated hand, where predicted gesture
classes are mapped to finger positions. A low-cost prototype must balance:

- grip strength
- servo torque
- finger range of motion
- power draw
- weight
- ease of assembly
- reliability

## Papers Included

| File | Topic |
| --- | --- |
| `P1 Prosthetic Hand Control Using EMG Sensor.pdf` | EMG prosthetic control |
| `P2 Review-on-Design-and-Development-of-Robotic-Arm-Generation-1.pdf` | Robotic arm design review |
| `P3 EMGsignalstocontrolprosthesisreport.pdf` | EMG prosthesis control report |
| `P4 Mohammadi18X-LimbASoftProstheticHandwithUser-FriendlyInterface2.pdf` | Soft prosthetic hand interface |
| `P5 A_practical_3D-printed_soft_robotic_prosthetic_han.pdf` | 3D printed prosthetic hand |
| `1 Real-Time EMG Signal Classification via Recurrent Neural Networks.pdf` | Real-time EMG classification |
| `2 Development of a Low-Cost Prosthetic Hand Using Electromyography and Machine Learning.pdf` | Low-cost EMG prosthetic hand |
| `EMG Signal Processing for Hand Motion Pattern.pdf` | EMG processing |
| `Enhanced Hand Gesture Recognition with Surface Electromyogram and Machine Learning.pdf` | sEMG gesture recognition |
| `Development of an EMG sensor wristband for controlling a prosthetic hand in VR.pdf` | EMG wristband control |
| `sEMG-Based Natural Control Interface for a Variable Stiffness Transradial Hand Prosthesis.pdf` | Natural prosthesis control |

## Design Decisions Supported By Research

| Decision | Reason |
| --- | --- |
| Use EMG signals | Muscle activation gives intent information before movement |
| Use filtering | Raw EMG is noisy and affected by interference |
| Use windowed features | Stable feature vectors are easier for ML classifiers |
| Use 64 time-domain features | Lightweight enough for embedded deployment |
| Use Random Forest baseline | Strong interpretable classical ML benchmark |
| Use TFLite model | More suitable for ESP32 deployment path |
| Use servo-driven fingers | Simple, low-cost actuation for prototype |

## Research Gaps To Address In Final Report

- Live testing is still needed to compare offline accuracy with real-time use.
- Electrode placement should be documented during final demo.
- Servo response time and grip reliability should be measured.
- The final system should report latency from EMG window capture to finger
  movement.
