"""Signal filtering and normalization utilities for EMG channels."""

from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.signal import butter, iirnotch, lfilter

from config import CHANNELS


def bandpass_filter(
    signal: pd.Series | np.ndarray,
    lowcut: float = 20,
    highcut: float = 450,
    fs: int = 1000,
    order: int = 4,
) -> np.ndarray:
    """Apply a Butterworth band-pass filter to one EMG channel."""
    nyquist = 0.5 * fs
    b, a = butter(order, [lowcut / nyquist, highcut / nyquist], btype="band")
    return lfilter(b, a, signal)


def notch_filter(
    signal: pd.Series | np.ndarray,
    notch_freq: float = 50,
    fs: int = 1000,
    quality_factor: float = 30,
) -> np.ndarray:
    """Remove power-line noise from one EMG channel."""
    b, a = iirnotch(notch_freq / (0.5 * fs), quality_factor)
    return lfilter(b, a, signal)


def minmax_normalize(series: pd.Series | np.ndarray) -> np.ndarray:
    """Scale a channel to the 0..1 range, preserving flat signals as zero."""
    values = np.asarray(series, dtype=float)
    value_min = np.min(values)
    value_max = np.max(values)
    span = value_max - value_min
    if span == 0:
        return np.zeros_like(values, dtype=float)
    return (values - value_min) / span


def preprocess_emg_frame(
    df: pd.DataFrame,
    channels: list[str] | None = None,
    fs: int = 1000,
    normalize: bool = True,
) -> pd.DataFrame:
    """Filter and optionally normalize all EMG channels in a dataframe."""
    channels = channels or CHANNELS
    processed = df.copy()
    for channel in channels:
        filtered = bandpass_filter(processed[channel], fs=fs)
        filtered = notch_filter(filtered, fs=fs)
        processed[channel] = minmax_normalize(filtered) if normalize else filtered
    return processed
