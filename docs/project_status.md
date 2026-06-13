# Project Status

## Completed

### Research

- Literature collected in `references/`
- Research summary started
- Related papers include EMG classification, prosthetic hand design, low-cost
  robotic arms, and embedded control

### Data

- EMG dataset placed in `data/`
- Dataset explanation documented
- Dataset columns and class labels identified

### ML Pipeline

- Signal preprocessing designed
- Feature extraction finalized at 64 features
- Random Forest model trained
- TensorFlow/Keras model exported
- TFLite and quantized TFLite files generated
- C header generated for embedded deployment

### Hardware

- CAD files organized under `hardware/cad/`
- Component list started
- Wiring and assembly notes started
- ESP32 firmware prototype exists

### Documentation

- GitHub-style folder structure created
- Dataset README created
- Model results documented
- Setup and project overview docs added

## In Progress

- Documentation cleanup
- Firmware correction for 64 input features and 8 output classes
- Planning live EMG acquisition and feature extraction on ESP32

## Remaining Work

### ML

- Generate final confusion matrix image
- Re-run training from cleaned scripts
- Decide whether to keep 8 output slots or retrain a compact 7-class embedded
  model
- Validate on live EMG signals

### Firmware

- Upload and compile the updated ESP32 sketch in Arduino IDE
- Tune TensorFlow Lite Micro library compatibility if the local Arduino setup
  uses a different API version
- Calibrate servo pose arrays after mechanical assembly
- Replace single-sensor prototype mode with true 8-channel input or retrain for
  the actual EMG sensor count
- Validate class predictions with live EMG readings

### Hardware

- Assemble printed parts
- Mount servos
- Connect tendon or linkage mechanism
- Calibrate each finger
- Test external power stability

### Final Presentation

- Record demo
- Add final testing results
- Finalize report and presentation
