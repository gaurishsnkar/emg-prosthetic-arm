"""Feature extraction and windowing for EMG gesture classification."""

from __future__ import annotations

import numpy as np
import pandas as pd

from config import CHANNELS, CLASS_COLUMN, FEATURE_COLUMNS, WINDOW_SIZE, OVERLAP


def extract_features(segment: pd.DataFrame, wamp_threshold: float = 0.05) -> dict[str, float]:
    """Extract 8 time-domain features per EMG channel, giving 64 total features."""
    features: dict[str, float] = {}

    for channel in CHANNELS:
        signal = segment[channel].to_numpy(dtype=float)
        features[f"{channel}_mean"] = float(np.mean(signal))
        features[f"{channel}_rms"] = float(np.sqrt(np.mean(signal**2)))
        features[f"{channel}_std"] = float(np.std(signal))
        features[f"{channel}_var"] = float(np.var(signal))
        features[f"{channel}_mav"] = float(np.mean(np.abs(signal)))
        features[f"{channel}_zcr"] = float(np.sum(np.diff(np.sign(signal)) != 0))
        features[f"{channel}_ssc"] = float(np.sum((np.diff(signal, 2) ** 2) > 0.01))
        features[f"{channel}_wamp"] = float(np.sum(np.abs(np.diff(signal)) > wamp_threshold))

    return features


def segment_signal(
    df: pd.DataFrame,
    window_size: int = WINDOW_SIZE,
    overlap: float = OVERLAP,
    class_column: str = CLASS_COLUMN,
    include_unmarked: bool = False,
) -> tuple[pd.DataFrame, np.ndarray]:
    """Create stable-label windows and extract feature rows.

    A window is accepted only when all samples in it belong to one gesture class.
    By default class 0 is skipped because it is unmarked data.
    """
    if not 0 <= overlap < 1:
        raise ValueError("overlap must be in the range [0, 1).")

    step = max(1, int(window_size * (1 - overlap)))
    feature_rows: list[dict[str, float]] = []
    labels: list[int] = []

    for start in range(0, len(df) - window_size + 1, step):
        window = df.iloc[start : start + window_size]
        window_labels = window[class_column]
        if window_labels.nunique() != 1:
            continue

        class_id = int(window_labels.iloc[0])
        if class_id == 0 and not include_unmarked:
            continue

        feature_rows.append(extract_features(window[CHANNELS]))
        labels.append(class_id)

    features = pd.DataFrame(feature_rows)
    if not features.empty:
        features = features.reindex(columns=FEATURE_COLUMNS)
    return features, np.asarray(labels, dtype=int)
