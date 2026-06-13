"""Evaluate saved EMG models and inspect deployment shapes."""

from __future__ import annotations

import argparse
import json

import joblib
import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from config import MODEL_DIR, RANDOM_STATE, RESULTS_DIR
from dataset import build_feature_dataset


def inspect_tflite(path):
    """Return input/output tensor details for a TFLite model."""
    import tensorflow as tf

    interpreter = tf.lite.Interpreter(model_path=str(path))
    interpreter.allocate_tensors()
    return {
        "inputs": [
            {
                "name": item["name"],
                "shape": item["shape"].tolist(),
                "shape_signature": item["shape_signature"].tolist(),
                "dtype": str(item["dtype"]),
            }
            for item in interpreter.get_input_details()
        ],
        "outputs": [
            {
                "name": item["name"],
                "shape": item["shape"].tolist(),
                "shape_signature": item["shape_signature"].tolist(),
                "dtype": str(item["dtype"]),
            }
            for item in interpreter.get_output_details()
        ],
    }


def evaluate_random_forest(model_path, max_rows=None, preprocess=True):
    """Rebuild the feature dataset and evaluate a saved Random Forest model."""
    features, labels = build_feature_dataset(max_rows=max_rows, preprocess=preprocess)
    _, x_test, _, y_test = train_test_split(
        features,
        labels,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=labels,
    )
    model = joblib.load(model_path)
    predictions = model.predict(x_test)
    return {
        "accuracy": accuracy_score(y_test, predictions),
        "classes": [int(item) for item in model.classes_],
        "feature_count": int(model.n_features_in_),
        "classification_report": classification_report(
            y_test, predictions, output_dict=True, zero_division=0
        ),
        "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-rows", type=int, default=None)
    parser.add_argument("--skip-preprocess", action="store_true")
    parser.add_argument("--skip-rf", action="store_true")
    args = parser.parse_args()

    RESULTS_DIR.mkdir(exist_ok=True)
    report = {
        "tflite": {
            "model": inspect_tflite(MODEL_DIR / "model.tflite"),
            "quantized_model": inspect_tflite(MODEL_DIR / "model_quant.tflite"),
        }
    }
    if not args.skip_rf:
        report["random_forest"] = evaluate_random_forest(
            MODEL_DIR / "emg_rf_model.pkl",
            max_rows=args.max_rows,
            preprocess=not args.skip_preprocess,
        )

    output_path = RESULTS_DIR / "evaluation_report.json"
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
