"""Shared configuration for the EMG gesture-classification pipeline."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "EMG-data.csv"
MODEL_DIR = PROJECT_ROOT / "models"
RESULTS_DIR = PROJECT_ROOT / "results"

CHANNELS = [f"channel{i}" for i in range(1, 9)]
CLASS_COLUMN = "class"
SUBJECT_COLUMN = "label"
TIME_COLUMN = "time"

GESTURE_LABELS = {
    0: "unmarked",
    1: "rest",
    2: "fist",
    3: "wrist_flexion",
    4: "wrist_extension",
    5: "radial_deviation",
    6: "ulnar_deviation",
    7: "extended_palm",
}

FEATURES_PER_CHANNEL = [
    "mean",
    "rms",
    "std",
    "var",
    "mav",
    "zcr",
    "ssc",
    "wamp",
]

FEATURE_COLUMNS = [
    f"{channel}_{feature}"
    for channel in CHANNELS
    for feature in FEATURES_PER_CHANNEL
]

WINDOW_SIZE = 250
OVERLAP = 0.5
SAMPLE_RATE = 1000
RANDOM_STATE = 42
