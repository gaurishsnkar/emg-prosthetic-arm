"""Convert the SavedModel MLP to standard and quantized TFLite artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path

import tensorflow as tf

from config import MODEL_DIR


def convert_tflite_to_header(input_file, output_file, array_name="model_tflite"):
    """Write a C header containing a TFLite model byte array."""
    data = input_file.read_bytes()
    with output_file.open("w", encoding="utf-8") as f:
        f.write(f"unsigned char {array_name}[] = {{\n")
        for index, byte in enumerate(data):
            if index % 12 == 0:
                f.write("\n ")
            f.write(f"0x{byte:02x}, ")
        f.write("\n};\n")
        f.write(f"unsigned int {array_name}_len = {len(data)};\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--saved-model", default=MODEL_DIR / "saved_model")
    parser.add_argument("--tflite", default=MODEL_DIR / "model.tflite")
    parser.add_argument("--quant-tflite", default=MODEL_DIR / "model_quant.tflite")
    parser.add_argument("--header", default=MODEL_DIR / "model_quant.h")
    args = parser.parse_args()
    saved_model = Path(args.saved_model)
    tflite_path = Path(args.tflite)
    quant_tflite_path = Path(args.quant_tflite)
    header_path = Path(args.header)

    converter = tf.lite.TFLiteConverter.from_saved_model(str(saved_model))
    tflite_model = converter.convert()
    tflite_path.write_bytes(tflite_model)

    quant_converter = tf.lite.TFLiteConverter.from_saved_model(str(saved_model))
    quant_converter.optimizations = [tf.lite.Optimize.DEFAULT]
    quant_model = quant_converter.convert()
    quant_tflite_path.write_bytes(quant_model)

    convert_tflite_to_header(quant_tflite_path, header_path)


if __name__ == "__main__":
    main()
