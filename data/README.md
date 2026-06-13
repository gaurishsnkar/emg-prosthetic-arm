# EMG Gesture Dataset

This project uses an EMG gesture-recognition dataset based on Myo Thalmic
bracelet recordings.

## Source

- UCI dataset: https://archive.ics.uci.edu/ml/datasets/EMG+data+for+gestures
- Kaggle mirror used during development:
  https://www.kaggle.com/datasets/sojanprajapati/emg-signal-for-gesture-recognition/data

## Dataset Shape

- Rows: 4,237,907
- Columns: 11
- Subjects: 36
- EMG channels: 8

## Columns

| Column | Description |
| --- | --- |
| `time` | Time in milliseconds |
| `channel1` to `channel8` | EMG sensor channels |
| `class` | Gesture class |
| `label` | Subject ID |

## Class Labels

| Class | Meaning |
| --- | --- |
| 0 | Unmarked data |
| 1 | Hand at rest |
| 2 | Fist |
| 3 | Wrist flexion |
| 4 | Wrist extension |
| 5 | Radial deviation |
| 6 | Ulnar deviation |
| 7 | Extended palm |

Class `0` is skipped during final supervised training because it represents
unmarked data rather than a useful prosthetic-hand command.
