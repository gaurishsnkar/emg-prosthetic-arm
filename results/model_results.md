# Model Results

## Current Finalized Pipeline

The finalized ML pipeline uses the following stages:

1. Load raw EMG data from `data/EMG-data.csv`.
2. Apply a 20-450 Hz band-pass filter to each EMG channel.
3. Apply a 50 Hz notch filter for power-line noise removal.
4. Normalize each EMG channel with min-max scaling.
5. Segment the signal into 250-sample windows with 50% overlap.
6. Keep only stable windows where every sample has the same non-zero gesture class.
7. Extract 8 time-domain features per channel:
   `mean`, `rms`, `std`, `var`, `mav`, `zcr`, `ssc`, and `wamp`.
8. Train/evaluate models using 64 total features.

Feature definitions and feature-selection justification are documented in
`docs/feature_extraction.md`. Waveform Length and frequency-domain features are
also documented there as recommended future comparison features, but they are
not part of the current 64-feature embedded model.

## Saved Random Forest Model

Artifact: `models/emg_rf_model.pkl`

- Model type: `RandomForestClassifier`
- Estimators: 100
- Input feature count: 64
- Trained classes: `1, 2, 3, 4, 5, 6, 7`
- Final software evaluation accuracy: **93.21%**
- Evaluation report: `results/evaluation_report.json`
- Confusion matrix: `results/plots/confusion_matrix.png`

Final classification report:

| Class | Precision | Recall | F1-score | Per-class accuracy | Support |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 0.98 | 0.99 | 0.99 | 99.13% | 343 |
| 2 | 0.95 | 0.97 | 0.96 | 97.29% | 332 |
| 3 | 0.91 | 0.92 | 0.91 | 91.59% | 345 |
| 4 | 0.89 | 0.95 | 0.92 | 95.07% | 345 |
| 5 | 0.94 | 0.91 | 0.92 | 91.01% | 345 |
| 6 | 0.94 | 0.89 | 0.91 | 88.51% | 348 |
| 7 | 1.00 | 0.37 | 0.54 | 36.84% | 19 |
| **Overall** |  |  |  | **93.21%** | **2077** |

![Random Forest confusion matrix](plots/confusion_matrix.png)

Class `7` has the weakest recall because it has very low support compared with
the other gesture classes. This should be mentioned as a dataset imbalance
limitation in the final report.

## Saved TFLite Model

Artifacts:

- `models/saved_model/`
- `models/model.tflite`
- `models/model_quant.tflite`
- `models/model_quant.h`

Verified model signature:

- Input shape: `[1, 64]`
- Output shape: `[1, 8]`
- Input dtype: `float32`
- Output dtype: `float32`

Important deployment note: the current TFLite model has 8 output slots because
the Keras notebook used raw class IDs with `to_categorical`. Class `0` is still
an output index, even though class `0` is unmarked data and should not be used
as a prosthetic command. Firmware should therefore treat output index `0` as
`unmarked/ignore` and map classes `1..7` to real gestures.

## Remaining ML Tasks

- Decide whether the final embedded model should keep 8 raw class outputs or be
  retrained with compact 7-class output indexing.
- Validate predictions on live EMG samples, not only the offline dataset split.
