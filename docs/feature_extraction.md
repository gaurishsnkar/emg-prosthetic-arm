# Feature Extraction

Feature extraction converts each EMG window into numerical values that a
machine-learning model can classify. The current deployed model uses 8 EMG
channels and 8 features per channel, producing a 64-value feature vector.

## Windowing

The signal is divided into fixed-length windows:

| Parameter | Value |
| --- | --- |
| Window size | 250 samples |
| Overlap | 50% |
| Channels | 8 |
| Features per channel | 8 |
| Final input size | 64 features |

Only stable windows are used for supervised training. A window is accepted when
all samples inside it belong to the same non-zero gesture class.

## Implemented Features

### Root Mean Square

RMS measures the signal power in a window.

```text
RMS = sqrt((1 / N) * sum(x_i^2))
```

Why it is used:

- EMG amplitude increases with muscle activation.
- RMS is robust for estimating contraction strength.
- It is widely used in EMG control systems.

### Mean Absolute Value

MAV measures the average absolute amplitude.

```text
MAV = (1 / N) * sum(|x_i|)
```

Why it is used:

- It captures overall muscle effort.
- It is simple and efficient for embedded systems.
- It works well with classical classifiers such as Random Forest.

### Zero Crossing

Zero Crossing counts how often the signal changes sign.

```text
ZC = count(sign(x_i) != sign(x_{i-1}))
```

Why it is used:

- It captures frequency-like activity in the time domain.
- It helps distinguish gestures with different signal oscillation patterns.
- It is cheaper to compute than full frequency-domain analysis.

### Slope Sign Changes

SSC counts changes in signal slope.

```text
SSC = count((x_i - x_{i-1}) * (x_{i-1} - x_{i-2}) < 0)
```

The project implementation uses a second-difference threshold to reduce noise
sensitivity.

Why it is used:

- It describes signal complexity and local shape changes.
- It helps separate gestures with similar amplitude but different waveform
  patterns.
- It is suitable for real-time microcontroller implementation.

### Willison Amplitude

WAMP counts how often the difference between adjacent samples exceeds a
threshold.

```text
WAMP = count(|x_i - x_{i-1}| > threshold)
```

Why it is used:

- It measures rapid changes in EMG activity.
- It is useful for detecting active muscle transitions.
- It is computationally light.

### Mean, Standard Deviation, And Variance

These statistical features describe the distribution of each EMG window.

Why they are used:

- Mean captures baseline shift.
- Standard deviation captures spread of the signal.
- Variance captures signal energy variation.
- Together, they provide simple statistical context for each channel.

## Features Requested For Extension

The following features are important in EMG literature and are recommended for
future model comparison. They are documented here because they strengthen the
ML explanation, but they are not part of the current 64-feature deployed model.

### Waveform Length

Waveform Length measures cumulative signal variation.

```text
WL = sum(|x_i - x_{i-1}|)
```

Why it is useful:

- It captures both amplitude and frequency behavior.
- It often performs well in EMG gesture classification.
- It is still efficient enough for embedded systems.

Adding WL to the current pipeline would increase the feature vector from 64 to
72 features, so the model and firmware input size would need retraining and
updates.

### Frequency-Domain Features

Common EMG frequency features include:

| Feature | Meaning |
| --- | --- |
| Mean frequency | Average frequency weighted by power |
| Median frequency | Frequency that divides the power spectrum into two equal halves |
| Peak frequency | Frequency with maximum spectral power |
| Spectral energy | Total signal energy in the frequency domain |

Why they are useful:

- They capture muscle fatigue and frequency distribution.
- They may improve class separation when time-domain features are not enough.
- They provide deeper signal information for analysis.

Why they are not in the current deployed model:

- They require FFT or spectral estimation.
- They are more expensive for real-time ESP32 deployment.
- The current model and firmware are already aligned to 64 time-domain
  features.

## Feature Selection Justification

The current feature set was selected because it balances accuracy, simplicity,
and embedded feasibility.

| Requirement | Reason |
| --- | --- |
| Good gesture separation | RMS, MAV, ZC, SSC, WAMP capture amplitude and waveform behavior |
| Fast computation | All selected features can be computed directly from a time window |
| ESP32-friendly | No heavy FFT processing is required |
| Literature support | Time-domain EMG features are common in prosthetic-control research |
| Firmware alignment | The deployed TFLite model expects exactly 64 input features |

## Final Note

For the current GitHub version, the finalized deployed model remains:

```text
8 channels x 8 features = 64 input features
```

Waveform Length and frequency-domain features should be added in a future
model-comparison experiment if the project is extended beyond the current
embedded deployment milestone.
