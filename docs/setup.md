# Setup Guide

## Python Setup

Install Python dependencies:

```bash
pip install -r requirements.txt
```

## Dataset

The expected dataset path is:

```text
data/EMG-data.csv
```

Dataset details are documented in:

```text
data/README.md
```

## Verify Model Shapes

Run:

```bash
python src/evaluate_model.py --skip-rf
```

Expected TFLite shape:

```text
input:  [1, 64]
output: [1, 8]
```

## Train Random Forest

```bash
python src/train_model.py --model rf
```

This writes:

```text
models/emg_rf_model.pkl
results/training_metrics.json
```

## Train Keras MLP

```bash
python src/train_model.py --model mlp
```

This writes:

```text
models/saved_model/
results/training_metrics.json
```

## Convert to TFLite

```bash
python src/convert_to_tflite.py
```

This writes:

```text
models/model.tflite
models/model_quant.tflite
models/model_quant.h
```

## Firmware Setup

Open the firmware sketch:

```text
firmware/esp32_tflite_prosthetic/C_file.ino
```

Before uploading, verify:

- TensorFlow Lite Micro library is available in Arduino IDE
- servo library is available
- `model_quant.h` is in the firmware folder
- ESP32 board package is installed
- servo power comes from an external 5V supply
- ESP32 and servo power supply share common ground
