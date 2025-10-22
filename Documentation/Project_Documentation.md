# Ball and Beam System — Research Progress and Future Plan
**Author:** Hari Prasad Adhikari  
**Department of Electrical Engineering, IOE Purwanchal Campus**  
**Project:** Data-Driven Modeling of Ball and Beam System  
**Status:** Experimental Phase Completed | Modeling Phase in Progress

---

## 1. Introduction
The Ball and Beam system is a standard benchmark in control engineering, representing an underactuated and inherently unstable system.  
This project extends the classical PID-based control approach toward a **data-driven modeling framework**, where experimentally collected data are used to identify and validate dynamic models of the system.

The objective is to:
1. Design and tune a stable PID controller for ball position control.  
2. Collect high-quality experimental data from the physical setup.  
3. Develop a data-driven model that replicates real system behavior.  
4. Compare physical and modeled responses for validation.

---

## 2. Work Completed

### Experimental Setup
- **Controller:** Arduino Uno  
- **Actuator:** SG90 / MG90S servo motor (beam angle control)  
- **Sensor:** HC-SR04 ultrasonic sensor (ball distance measurement)  
- **Interface:** Python (real-time communication and data logging)

The beam angle is adjusted using a servo motor to roll the ball toward the setpoint. As the ball approaches the target, the beam gradually levels to maintain balance.

### Data Acquisition
- Implemented `ballbalance01.py` for real-time data collection and visualization.  
- Logs distance, setpoint, and time into timestamped CSV files.  
- Supports continuous experimental sessions with automatic file creation.

### Data Analysis
- Developed `visualization_pid.py` for post-experiment data visualization.  
- Applies noise filtering and moving-average smoothing.  
- Compares real and reference trajectories to evaluate PID tuning quality.

### PID Tuning
- PID gains were tuned experimentally for stable and responsive control.  
- System response analyzed for different disturbances and initial displacements.  
- Multiple datasets collected for modeling.

---

## 3. Observations
- The system behaves as a second-order underdamped dynamic system.  
- Ultrasonic sensor readings show minor latency and nonlinearity near the range limits.  
- Servo backlash and beam vibration affect measurement precision.  
- PID controller achieves stable control but remains sensitive to noise.

---

## 4. Next Steps

### Step 1 — Data-Driven Modeling
Use logged experimental data to identify a discrete-time dynamic model:

\[
x_{k+1} = f(x_k, u_k)
\]

Planned approaches:
- Linear ARX / ARMAX model estimation  
- Polynomial regression on input–output data  
- State-space model fitting using least squares  
- LSTM or RNN networks for nonlinear modeling

### Step 2 — Model Validation
- Split dataset into training and testing sets.  
- Compare predicted vs measured ball positions.  
- Evaluate performance using RMSE, R², overshoot, and settling time.

### Step 3 — Comparative Analysis
- Compare system behavior under:
  1. Experimental PID control  
  2. Data-driven model simulation  
- Assess accuracy and limitations of both methods.

---

## 5. Future Work
- Implement **Model Predictive Control (MPC)** using the identified model.  
- Explore **adaptive** or **reinforcement learning** controllers.  
- Expand the dataset with varied PID gains and initial positions.  
- Publish dataset and results for benchmarking purposes.  

---

## 6. Challenges
- Measurement noise and delay from the ultrasonic sensor.  
- Servo backlash and beam vibration introduce nonlinearity.  
- Maintaining consistent initial conditions for repeatability.  

These will be addressed using noise-tolerant modeling methods (Kalman filtering, robust regression, or neural networks).

---

## 7. Summary
The experimental setup is complete and functional, providing reliable control and rich datasets for modeling.  
The next stage focuses on identifying a data-driven model and validating it against real system behavior.  
This project connects classical control theory with modern data-driven modeling, forming a foundation for advanced control applications such as MPC and learning-based controllers.

**Keywords:** Ball and Beam, PID Control, Data-Driven Modeling, System Identification, Real-Time Control
