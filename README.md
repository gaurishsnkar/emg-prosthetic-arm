# EMG-Controlled Prosthetic Arm

An EMG-based prosthetic-hand control project that combines surface
electromyography, machine-learning gesture recognition, TensorFlow Lite
deployment, ESP32 firmware, and 3D-printable prosthetic-hand hardware.

The project is organized as a complete engineering workflow: research,
dataset preparation, signal preprocessing, feature extraction, model training,
embedded deployment, mechanical design, and final documentation.

## Project Goal

The goal is to classify hand and wrist gestures from EMG signals and use those
predictions to control servo-driven fingers in a prosthetic hand.

## Current Status

Completed:

- EMG dataset collected and organized
- research papers collected
- preprocessing and feature-extraction pipeline built
- Random Forest baseline trained
- Keras/TensorFlow model exported
- TFLite and quantized TFLite files generated
- C header generated for embedded deployment
- ESP32 firmware prototype created
- CAD/STL prosthetic-hand files organized
- reports, diagrams, and presentation assets collected

Remaining:

- replace simulated firmware input with live EMG feature extraction
- calibrate servo angles on the physical hand
- validate predictions on live EMG signals
- record final demo and testing results

## Repository Structure

| Path | Purpose |
| --- | --- |
| `data/` | EMG dataset notes and CSV file |
| `notebooks/` | Original experimental notebooks |
| `src/` | Clean reusable ML pipeline scripts |
| `models/` | Trained models, TFLite files, and C header |
| `firmware/` | ESP32/TensorFlow Lite Micro firmware |
| `hardware/` | CAD files, component list, wiring, and assembly notes |
| `results/` | Model results, plots, and evaluation reports |
| `docs/` | Reports, diagrams, and project documentation |
| `references/` | Research papers and literature summary |

## System Workflow

```text
EMG signal
  -> filtering and normalization
  -> window segmentation
  -> time-domain feature extraction
  -> gesture classification
  -> ESP32 inference
  -> servo finger movement
```

## Dataset

The dataset contains EMG recordings from a Myo Thalmic bracelet with 8 EMG
channels. It includes 36 subjects and gesture labels for rest, fist, wrist
flexion, wrist extension, radial deviation, ulnar deviation, and extended palm.

See [data/README.md](data/README.md) for details.

## Machine Learning Pipeline

The finalized ML pipeline extracts 8 features from each of the 8 EMG channels,
giving 64 total input features.

Features:

- mean
- RMS
- standard deviation
- variance
- mean absolute value
- zero crossing rate
- slope sign changes
- Willison amplitude

Main scripts:

```bash
python src/evaluate_model.py --skip-rf
python src/train_model.py --model rf
python src/train_model.py --model mlp
python src/convert_to_tflite.py
```

See [results/model_results.md](results/model_results.md) for model status.
See [docs/feature_extraction.md](docs/feature_extraction.md) for feature
definitions and selection justification.

## Model Artifacts

| File | Description |
| --- | --- |
| `models/emg_rf_model.pkl` | Random Forest baseline |
| `models/saved_model/` | TensorFlow SavedModel |
| `models/model.tflite` | TFLite model |
| `models/model_quant.tflite` | Quantized TFLite model |
| `models/model_quant.h` | C header for firmware |

Verified deployment shape:

- Input: `[1, 64]`
- Output: `[1, 8]`

Output index `0` represents unmarked data. Gesture-control firmware should
ignore class `0` and use classes `1..7` for real commands.

## Hardware

The hardware side includes:

- ESP32 controller
- EMG sensor input
- servo motors for finger actuation
- external 5V servo supply
- common ground between ESP32, EMG sensor, and servo power
- 3D-printed prosthetic-hand components

See:

- [hardware/components.md](hardware/components.md)
- [hardware/wiring.md](hardware/wiring.md)
- [hardware/assembly_guide.md](hardware/assembly_guide.md)

## Documentation

Important supporting files:

- [docs/project_overview.md](docs/project_overview.md)
- [docs/setup.md](docs/setup.md)
- [docs/project_status.md](docs/project_status.md)
- [references/research_summary.md](references/research_summary.md)

## Installation

Create a Python environment, then install dependencies:

```bash
pip install -r requirements.txt
```

## Next Development Step

The next technical milestone is firmware completion:

1. read live EMG sensor data on ESP32
2. compute the same 64 features used during training
3. feed those features into the TFLite model
4. map predicted classes to calibrated servo gestures
