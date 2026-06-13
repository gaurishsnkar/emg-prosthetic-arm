"""Dataset loading helpers for the EMG gesture dataset."""

from __future__ import annotations

import pandas as pd

from config import CHANNELS, CLASS_COLUMN, DATA_PATH, SUBJECT_COLUMN, TIME_COLUMN
from feature_extraction import segment_signal
from signal_processing import preprocess_emg_frame


def load_emg_data(path=DATA_PATH, max_rows: int | None = None) -> pd.DataFrame:
    """Load the raw EMG CSV and validate the expected columns."""
    df = pd.read_csv(path, nrows=max_rows)
    expected = [TIME_COLUMN, *CHANNELS, CLASS_COLUMN, SUBJECT_COLUMN]
    missing = [column for column in expected if column not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")
    return df


def build_feature_dataset(
    path=DATA_PATH,
    max_rows: int | None = None,
    preprocess: bool = True,
    window_size: int = 250,
    overlap: float = 0.5,
) -> tuple[pd.DataFrame, pd.Series]:
    """Load raw data, optionally preprocess it, then build feature windows."""
    df = load_emg_data(path=path, max_rows=max_rows)
    if preprocess:
        df = preprocess_emg_frame(df)
    features, labels = segment_signal(df, window_size=window_size, overlap=overlap)
    return features, pd.Series(labels, name=CLASS_COLUMN)
