"""Train Random Forest and Keras MLP models for EMG gesture classification."""

from __future__ import annotations

import argparse
import json

import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

from config import MODEL_DIR, RANDOM_STATE, RESULTS_DIR
from dataset import build_feature_dataset


def train_random_forest(features, labels, output_path):
    """Train and save the Random Forest baseline."""
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=labels,
    )
    model = RandomForestClassifier(n_estimators=100, random_state=RANDOM_STATE)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    joblib.dump(model, output_path)
    return {
        "accuracy": accuracy_score(y_test, predictions),
        "classification_report": classification_report(
            y_test, predictions, output_dict=True, zero_division=0
        ),
    }


def train_keras_mlp(features, labels, saved_model_dir, raw_class_outputs: bool = True):
    """Train and export the MLP used for TFLite deployment."""
    import tensorflow as tf
    from tensorflow.keras.layers import Dense, Input
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.utils import to_categorical

    x_train, x_test, y_train, y_test = train_test_split(
        features.astype(np.float32),
        labels,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=labels,
    )

    if raw_class_outputs:
        y_train_cat = to_categorical(y_train)
        y_test_cat = to_categorical(y_test)
        output_count = y_train_cat.shape[1]
    else:
        classes = sorted(np.unique(labels))
        class_to_index = {class_id: index for index, class_id in enumerate(classes)}
        y_train_cat = to_categorical([class_to_index[y] for y in y_train])
        y_test_cat = to_categorical([class_to_index[y] for y in y_test])
        output_count = len(classes)

    model = Sequential(
        [
            Input(shape=(features.shape[1],)),
            Dense(64, activation="relu"),
            Dense(64, activation="relu"),
            Dense(output_count, activation="softmax"),
        ]
    )
    model.compile(optimizer="adam", loss="categorical_crossentropy", metrics=["accuracy"])
    history = model.fit(
        x_train,
        y_train_cat,
        epochs=10,
        batch_size=32,
        validation_data=(x_test, y_test_cat),
        verbose=1,
    )
    loss, accuracy = model.evaluate(x_test, y_test_cat, verbose=0)
    model.export(saved_model_dir)
    return {
        "accuracy": float(accuracy),
        "loss": float(loss),
        "output_count": int(output_count),
        "history": history.history,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", choices=["rf", "mlp", "both"], default="rf")
    parser.add_argument("--max-rows", type=int, default=None)
    parser.add_argument("--skip-preprocess", action="store_true")
    parser.add_argument("--compact-keras-classes", action="store_true")
    args = parser.parse_args()

    MODEL_DIR.mkdir(exist_ok=True)
    RESULTS_DIR.mkdir(exist_ok=True)

    features, labels = build_feature_dataset(
        max_rows=args.max_rows,
        preprocess=not args.skip_preprocess,
    )
    if features.empty:
        raise ValueError("No stable non-zero gesture windows were extracted.")

    metrics = {
        "feature_count": int(features.shape[1]),
        "sample_count": int(features.shape[0]),
        "classes": sorted(int(label) for label in labels.unique()),
    }

    if args.model in {"rf", "both"}:
        metrics["random_forest"] = train_random_forest(
            features, labels, MODEL_DIR / "emg_rf_model.pkl"
        )

    if args.model in {"mlp", "both"}:
        metrics["mlp"] = train_keras_mlp(
            features,
            labels.to_numpy(),
            MODEL_DIR / "saved_model",
            raw_class_outputs=not args.compact_keras_classes,
        )

    output_path = RESULTS_DIR / "training_metrics.json"
    output_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
