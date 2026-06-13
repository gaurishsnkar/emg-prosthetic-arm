# Results

This folder stores model results, generated plots, and evaluation outputs.

## Current Files

| Path | Description |
| --- | --- |
| `model_results.md` | Human-readable model summary |
| `evaluation_report.json` | TFLite input/output inspection |
| `training_metrics.json` | Latest training run metrics |
| `plots/confusion_matrix.png` | Final Random Forest confusion matrix |
| `plots/emg_raw_plots/raw_emg_signals.png` | Raw EMG signal visualization |
| `plots/emg_feature_plots/` | Per-channel feature visualizations |
| `plots/model_training_visualizations/final_training_signal.png` | Training/pipeline visualization |

## Current Model Summary

- Feature count: 64
- Random Forest classes: `1..7`
- Random Forest final software accuracy: `93.21%`
- TFLite input shape: `[1, 64]`
- TFLite output shape: `[1, 8]`
- Output index `0`: unmarked data / ignore

## Remaining Result Artifacts

The following should be generated before final submission:

- final model comparison table
- live EMG test results
- servo response test results
- demo screenshots or video link
