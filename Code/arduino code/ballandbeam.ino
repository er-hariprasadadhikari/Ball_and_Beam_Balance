#include <Servo.h>

const int trigPin = 11;
const int echoPin = 10;
const int servoPin = 9;

Servo beamServo;

// PID constants
float Kp = 2.65;
float Ki = 0.35;
float Kd = 1.2;

// Setpoint
const float targetDistance = 10.0;

// Servo parameters
const int servoCenter = 90;
const int servoMin = 0;
const int servoMax = 130;

// PID variables
float previousError = 0;
float integral = 0;
unsigned long lastPIDTime = 0;
unsigned long prevLoopTime = 0;
const unsigned long loopInterval = 20;

#define NUM_READINGS 5
float readings[NUM_READINGS];
int readIndex = 0;
float total = 0;

unsigned long startTime = 0;
bool controlEnabled = false;

void setup() {
  Serial.begin(115200);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  beamServo.attach(servoPin);
  beamServo.write(servoCenter);

  for (int i = 0; i < NUM_READINGS; i++) {
    readings[i] = targetDistance;
    total += readings[i];
  }
}

float getSmoothedDistance() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);

  long duration = pulseIn(echoPin, HIGH, 20000);
  float distance = (duration * 0.0343) / 2.0;

  if (duration == 0 || distance <= 0 || distance > 100.0) {
    distance = readings[(readIndex - 1 + NUM_READINGS) % NUM_READINGS];
  }

  total -= readings[readIndex];
  readings[readIndex] = distance;
  total += readings[readIndex];
  readIndex = (readIndex + 1) % NUM_READINGS;

  return total / NUM_READINGS;
}

void loop() {
  // Serial command handling
  if (Serial.available()) {
    char c = Serial.read();
    if (c == 'S') {
      controlEnabled = true;
      startTime = millis();
      lastPIDTime = startTime;
      previousError = 0;
      integral = 0;
    } else if (c == 'R') {
      controlEnabled = false;
      beamServo.write(servoCenter);  // Reset to level
    }
  }

  if (!controlEnabled) return;

  unsigned long currentTime = millis();
  if (currentTime - prevLoopTime >= loopInterval) {
    prevLoopTime = currentTime;
    float deltaTime = (currentTime - lastPIDTime) / 1000.0;
    lastPIDTime = currentTime;

    float distance = getSmoothedDistance();
    float error = targetDistance - distance;
    float derivative = (error - previousError) / deltaTime;

    float tentativeOutput = Kp * error + Ki * integral + Kd * derivative;
    int predictedServo = servoCenter - tentativeOutput;

    if (predictedServo > servoMin && predictedServo < servoMax) {
      integral += error * deltaTime;
      integral = constrain(integral, -50.0, 50.0);
    }

    float output = Kp * error + Ki * integral + Kd * derivative;
    int servoPos = constrain(servoCenter - output, servoMin, servoMax);
    beamServo.write(servoPos);
    previousError = error;

    float elapsedTimeSec = (currentTime - startTime) / 1000.0;
    Serial.print(elapsedTimeSec, 3);
    Serial.print(",");
    Serial.print(distance, 3);
    Serial.print(",");
    Serial.println(targetDistance, 3);
  }
}
