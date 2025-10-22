import serial
import time
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import csv
import os
from datetime import datetime

# CONFIG
PORT = 'COM7'
BAUD_RATE = 115200
# Connect to Arduino
print("Connecting to Arduino...")
ser = serial.Serial(PORT, BAUD_RATE, timeout=1)
time.sleep(2)

def get_new_log_file():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"pid_log_{timestamp}.csv"
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Time (s)', 'Distance (cm)', 'Setpoint (cm)'])
    return filename

def parse_serial_line(line):
    try:
        parts = [float(x) for x in line.strip().split(',')]
        return parts if len(parts) == 3 else None
    except:
        return None

def run_experiment():
    log_file = get_new_log_file()
    print(f"Logging to: {log_file}")

    # Clear buffer & start control
    ser.reset_input_buffer()
    ser.write(b'S')
    print("PID control started...")

    # Data
    times, distances, setpoints = [], [], []

    fig, ax = plt.subplots()
    line1, = ax.plot([], [], label='Distance (cm)', color='blue')
    line2, = ax.plot([], [], label='Setpoint (cm)', color='red', linestyle='--')
    ax.set_title("Ball & Beam Balancing")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Distance (cm)")
    ax.legend()
    ax.grid(True)

    def update(frame):
        while ser.in_waiting:
            line = ser.readline().decode('utf-8').strip()
            data = parse_serial_line(line)
            if data:
                t, d, s = data
                times.append(t)
                distances.append(d)
                setpoints.append(s)
                with open(log_file, 'a', newline='') as f:
                    csv.writer(f).writerow([t, d, s])
                line1.set_data(times[-200:], distances[-200:])
                line2.set_data(times[-200:], setpoints[-200:])
                ax.relim()
                ax.autoscale_view()
        return line1, line2

    ani = FuncAnimation(fig, update, interval=50)
    plt.tight_layout()
    plt.show()

    # Stop control after plot is closed
    ser.write(b'R')
    print("PID control stopped and beam reset.\n")

# Repeat experiments
while True:
    cmd = input("Press [Enter] to start a new experiment or type 'q' to quit: ")
    if cmd.lower() == 'q':
        ser.write(b'R')
        break
    run_experiment()
