# Project Overview

## Problem Statement

Many prosthetic-hand systems are expensive or mechanically complex. This
project explores a low-cost EMG-controlled prosthetic hand that can recognize
muscle activity patterns and convert them into finger movements.

## Objective

Build a prototype prosthetic-hand control system that:

- reads EMG signals from the forearm
- classifies intended hand or wrist gestures
- runs inference in an embedded environment
- controls servo motors attached to prosthetic fingers
- remains understandable, reproducible, and suitable for academic presentation

## High-Level Architecture

```text
User forearm muscle activity
  -> EMG sensor / Myo-style signal source
  -> signal filtering
  -> window segmentation
  -> feature extraction
  -> ML classifier
  -> ESP32 deployment
  -> servo motor actuation
  -> prosthetic finger movement
```

## Main Project Areas

### Research

Research papers were collected on EMG signal processing, gesture recognition,
prosthetic hand design, low-cost robotic arms, and embedded control.

### Machine Learning

The ML pipeline uses time-domain features extracted from 8 EMG channels. The
current feature vector has 64 values per window.

### Embedded System

The firmware prototype loads a quantized TFLite model, captures EMG windows,
extracts the 64-feature input vector, and maps predicted gesture classes to
servo positions.

### Mechanical Design

The CAD folder contains STL files for the hand, fingers, forearm, bicep,
shoulder, and servo-holding components.

## Current Prototype Limitations

- Offline model testing has been done, but live EMG testing is still pending.
- Single-sensor prototype mode is useful for integration testing, but final
  accuracy needs true 8-channel input or retraining for the actual sensor.
- Servo angles need final calibration after mechanical assembly.
- The TFLite model currently outputs 8 classes, where index `0` is unmarked
  data and should be ignored during control.
