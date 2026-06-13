#include <Arduino.h>
#include <Servo.h>
#include <TensorFlowLite_ESP32.h>
#include "model_quant.h"

#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "tensorflow/lite/schema/schema_generated.h"
#include "tensorflow/lite/version.h"

// ===== Model constants verified from models/model_quant.tflite =====
constexpr int kInputFeatureCount = 64;
constexpr int kOutputClassCount = 8;
constexpr int kEmgChannelCount = 8;
constexpr int kFeaturesPerChannel = 8;
constexpr int kWindowSize = 250;
constexpr int kTensorArenaSize = 16 * 1024;

// Set true for a one-EMG-sensor prototype. The single sensor is copied across
// all 8 model channels, so this is for integration testing, not final accuracy.
constexpr bool kUseSingleSensorPrototype = true;
constexpr int kSingleEmgPin = 34;

// If using an 8-channel EMG front end, set kUseSingleSensorPrototype to false
// and update these pins to the actual ADC channels.
const int kEmgPins[kEmgChannelCount] = {34, 35, 32, 33, 36, 39, 34, 35};

// Servo pins: thumb, index, middle, ring, pinky.
const int kServoPins[5] = {13, 12, 14, 27, 26};

// Finger poses: thumb, index, middle, ring, pinky.
const int kPoseRest[5] = {20, 20, 20, 20, 20};
const int kPoseFist[5] = {165, 165, 165, 165, 165};
const int kPoseFlexion[5] = {120, 120, 120, 120, 120};
const int kPoseExtension[5] = {10, 10, 10, 10, 10};
const int kPoseRadial[5] = {45, 20, 20, 120, 120};
const int kPoseUlnar[5] = {120, 120, 20, 20, 45};
const int kPosePalm[5] = {0, 0, 0, 0, 0};
const int kPoseSafe[5] = {90, 90, 90, 90, 90};

uint8_t tensor_arena[kTensorArenaSize];
float emgWindow[kEmgChannelCount][kWindowSize];
float features[kInputFeatureCount];

const tflite::Model* model = nullptr;
tflite::MicroInterpreter* interpreter = nullptr;
TfLiteTensor* input = nullptr;
TfLiteTensor* output = nullptr;

Servo fingers[5];

float sqr(float value) {
  return value * value;
}

void writePose(const int pose[5]) {
  for (int i = 0; i < 5; i++) {
    fingers[i].write(pose[i]);
  }
}

void setupServos() {
  for (int i = 0; i < 5; i++) {
    fingers[i].attach(kServoPins[i]);
  }
  writePose(kPoseSafe);
}

void moveFingers(int classId) {
  switch (classId) {
    case 0:
      // Class 0 is unmarked data. Keep the previous pose.
      Serial.println("Class 0 ignored");
      return;
    case 1:
      writePose(kPoseRest);
      break;
    case 2:
      writePose(kPoseFist);
      break;
    case 3:
      writePose(kPoseFlexion);
      break;
    case 4:
      writePose(kPoseExtension);
      break;
    case 5:
      writePose(kPoseRadial);
      break;
    case 6:
      writePose(kPoseUlnar);
      break;
    case 7:
      writePose(kPosePalm);
      break;
    default:
      writePose(kPoseSafe);
      break;
  }
}

float readNormalizedAdc(int pin) {
  int raw = analogRead(pin);
  return raw / 4095.0f;
}

void captureEmgWindow() {
  for (int sample = 0; sample < kWindowSize; sample++) {
    if (kUseSingleSensorPrototype) {
      float value = readNormalizedAdc(kSingleEmgPin);
      for (int channel = 0; channel < kEmgChannelCount; channel++) {
        emgWindow[channel][sample] = value;
      }
    } else {
      for (int channel = 0; channel < kEmgChannelCount; channel++) {
        emgWindow[channel][sample] = readNormalizedAdc(kEmgPins[channel]);
      }
    }

    // Approximate 1 kHz sampling. Tune after measuring the real loop timing.
    delayMicroseconds(1000);
  }
}

void normalizeWindowPerChannel() {
  for (int channel = 0; channel < kEmgChannelCount; channel++) {
    float minValue = emgWindow[channel][0];
    float maxValue = emgWindow[channel][0];

    for (int i = 1; i < kWindowSize; i++) {
      minValue = min(minValue, emgWindow[channel][i]);
      maxValue = max(maxValue, emgWindow[channel][i]);
    }

    float span = maxValue - minValue;
    if (span < 0.000001f) {
      for (int i = 0; i < kWindowSize; i++) {
        emgWindow[channel][i] = 0.0f;
      }
      continue;
    }

    for (int i = 0; i < kWindowSize; i++) {
      emgWindow[channel][i] = (emgWindow[channel][i] - minValue) / span;
    }
  }
}

void extractChannelFeatures(int channel, int featureOffset) {
  float sum = 0.0f;
  float absSum = 0.0f;
  float squareSum = 0.0f;
  float wamp = 0.0f;
  float zcr = 0.0f;
  float ssc = 0.0f;

  for (int i = 0; i < kWindowSize; i++) {
    float value = emgWindow[channel][i];
    sum += value;
    absSum += fabs(value);
    squareSum += value * value;

    if (i > 0) {
      float previous = emgWindow[channel][i - 1];
      if ((previous >= 0.0f && value < 0.0f) || (previous < 0.0f && value >= 0.0f)) {
        zcr += 1.0f;
      }
      if (fabs(value - previous) > 0.05f) {
        wamp += 1.0f;
      }
    }

    if (i >= 2) {
      float secondDiff = value - 2.0f * emgWindow[channel][i - 1] + emgWindow[channel][i - 2];
      if (sqr(secondDiff) > 0.01f) {
        ssc += 1.0f;
      }
    }
  }

  float mean = sum / kWindowSize;
  float varianceSum = 0.0f;
  for (int i = 0; i < kWindowSize; i++) {
    varianceSum += sqr(emgWindow[channel][i] - mean);
  }

  float variance = varianceSum / kWindowSize;
  features[featureOffset + 0] = mean;
  features[featureOffset + 1] = sqrt(squareSum / kWindowSize);
  features[featureOffset + 2] = sqrt(variance);
  features[featureOffset + 3] = variance;
  features[featureOffset + 4] = absSum / kWindowSize;
  features[featureOffset + 5] = zcr;
  features[featureOffset + 6] = ssc;
  features[featureOffset + 7] = wamp;
}

void buildFeatureVector() {
  captureEmgWindow();
  normalizeWindowPerChannel();

  for (int channel = 0; channel < kEmgChannelCount; channel++) {
    extractChannelFeatures(channel, channel * kFeaturesPerChannel);
  }
}

int predictClass() {
  for (int i = 0; i < kInputFeatureCount; i++) {
    input->data.f[i] = features[i];
  }

  if (interpreter->Invoke() != kTfLiteOk) {
    Serial.println("Inference failed");
    return -1;
  }

  int predictedClass = -1;
  float maxScore = -1.0f;

  for (int classId = 0; classId < kOutputClassCount; classId++) {
    float score = output->data.f[classId];
    Serial.print("class ");
    Serial.print(classId);
    Serial.print(": ");
    Serial.println(score, 5);

    if (score > maxScore) {
      maxScore = score;
      predictedClass = classId;
    }
  }

  Serial.print("Predicted class: ");
  Serial.print(predictedClass);
  Serial.print(" score: ");
  Serial.println(maxScore, 5);

  return predictedClass;
}

bool setupTensorFlowLite() {
  model = tflite::GetModel(model_tflite);
  if (model->version() != TFLITE_SCHEMA_VERSION) {
    Serial.println("Model schema version mismatch");
    return false;
  }

  static tflite::MicroMutableOpResolver<5> resolver;
  resolver.AddFullyConnected();
  resolver.AddSoftmax();
  resolver.AddRelu();
  resolver.AddQuantize();
  resolver.AddDequantize();

  static tflite::MicroInterpreter staticInterpreter(
      model, resolver, tensor_arena, kTensorArenaSize);
  interpreter = &staticInterpreter;

  if (interpreter->AllocateTensors() != kTfLiteOk) {
    Serial.println("Tensor allocation failed");
    return false;
  }

  input = interpreter->input(0);
  output = interpreter->output(0);

  Serial.print("Input elements: ");
  Serial.println(input->bytes / sizeof(float));
  Serial.print("Output elements: ");
  Serial.println(output->bytes / sizeof(float));

  return true;
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println("Starting EMG prosthetic hand firmware");
  analogReadResolution(12);
  setupServos();

  if (!setupTensorFlowLite()) {
    Serial.println("TensorFlow Lite setup failed. Servos moved to safe pose.");
    writePose(kPoseSafe);
    while (true) {
      delay(1000);
    }
  }
}

void loop() {
  buildFeatureVector();
  int predictedClass = predictClass();

  if (predictedClass >= 0) {
    moveFingers(predictedClass);
  }

  delay(100);
}
