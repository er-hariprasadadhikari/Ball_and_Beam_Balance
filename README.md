# Ball and Beam System: Data-Driven Modeling and PID Control

## 🎯 Overview
This project investigates **data-driven modeling** of a classical **Ball and Beam System**, combining **control theory** and **machine learning** principles. The primary objective is to develop an accurate data-driven dynamic model using experimentally obtained data from a real physical setup and compare its response with actual system behavior.

The Ball and Beam system represents a fundamental control problem — an **underactuated nonlinear system** where the control objective is to stabilize the position of a ball by manipulating the beam angle.

---

## ⚙️ Experimental Setup

### Hardware Components
- **Microcontroller:** Arduino Uno
- **Actuator:** SG90 / MG90S Servo Motor (controls beam angle)
- **Sensor:** HC-SR04 Ultrasonic Sensor (measures ball position)
- **Controller:** PID control implemented on Arduino
- **Interface:** Python (for serial data acquisition, visualization, and logging)

### Working Principle
When the ball is placed at a position different from the reference setpoint, the controller changes the beam’s angle to roll the ball toward the setpoint. As the ball approaches the target position, the beam gradually levels until it becomes horizontal again, maintaining the ball’s equilibrium position.

---

## 🧠 Mathematical Background

### 1. System Dynamics
For small beam angles (linearized around θ ≈ 0), the system equations can be approximated as:

\[ m r \ddot{x} = m g \sin(\theta) \approx m g \theta \]
\[ \ddot{x} = \frac{g}{L} \theta \]

Where:
- \( x \): Ball position (m)
- \( \theta \): Beam angle (rad)
- \( L \): Half-length of the beam (m)
- \( m \): Ball mass (kg)
- \( g \): Gravitational acceleration (9.81 m/s²)

The control input \( u \) (PWM signal) drives the servo motor to produce the beam angle \( \theta \), creating a coupling between electrical and mechanical subsystems.

### 2. PID Control
The controller calculates the PWM signal based on the error \( e(t) = x_{set} - x(t) \):

\[ u(t) = K_p e(t) + K_i \int e(t) dt + K_d \frac{de(t)}{dt} \]

Where:
- \( K_p \): Proportional gain (responsiveness)
- \( K_i \): Integral gain (steady-state correction)
- \( K_d \): Derivative gain (damping of oscillations)

This control law aims to minimize error, achieve fast settling, and maintain stability even with disturbances.

### 3. Data-Driven System Modeling
Once the physical system is tuned using PID, time-series data (position, setpoint, control output) are logged. Using these data, models such as:
- **ARX / ARMAX (AutoRegressive models)**,
- **State-space models**, or
- **Neural Network regressors**
can be trained to approximate the system’s transfer function.

The performance of the data-driven model is validated against unseen experimental runs to assess its fidelity.

---

## 🧩 Software Workflow

### Real-Time Experimentation (`ballbalance01.py`)
- Establishes serial communication with Arduino.
- Streams time, distance, and setpoint data.
- Logs data to timestamped CSV files.
- Provides real-time visualization with Matplotlib.

### Offline Visualization (`visualization_pid.py`)
- Loads CSV logs.
- Applies smoothing and filtering.
- Plots raw and filtered responses.
- Supports performance analysis and validation.

---

## 🧪 Research Methodology

1. **PID Tuning Phase**
   - Tune \( K_p, K_i, K_d \) iteratively.
   - Observe oscillations and settling times.

2. **Data Collection**
   - Conduct multiple experiments with varied conditions.
   - Log data as CSV files (Time, Distance, Setpoint).

3. **Data-Driven Modeling**
   - Train ARX, LSTM, or regression-based models.
   - Compare predicted vs measured system responses.

4. **Validation**
   - Compute RMSE, overshoot, and steady-state error.
   - Compare with physical system performance.

---

## 📁 Repository Structure

```
Ball-and-Beam-DataDriven-Modeling/
├── 📄 README.md
├── 📁 Code/
│   ├── 📄 ballbalance01.py
│   ├── 📄 visualization_pid.py
│   └── 📁 Arduino/
│       └── 📄 ball_and_beam_pid.ino
├── 📁 Data/
│   └── 📄 sample_pid_log.csv
├── 📁 Images/
│   └── 📄 setup_diagram.png
└── 📁 Documentation/
    └── 📄 notes.txt
```

---

## 🔬 Research Goals
- To combine control systems and data-driven modeling in a single framework.
- To develop predictive models for physical systems using experimental data.
- To demonstrate how classical control can complement modern data-driven techniques.

---

## 🧑‍💻 Future Work
- Gather large-scale datasets with varied PID parameters.
- Identify nonlinearities using deep learning.
- Implement Model Predictive Control (MPC) using the trained model.

---

## 👨‍🔬 Author
**Hari Prasad Adhikari**  
Department of Electrical Engineering, IOE Purwanchal Campus  
Tribhuvan University, Nepal

---

## 📜 License
For academic and research use only. All rights reserved by the author.
