#Namw- Aryan Jaiswal
#ID - 2025A7PS0067H
#Email id- f20250067@hyderbad.bits-pilani.ac.in
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# ----------------------------
# Step 1: Load and clean data
# ----------------------------
file_path = "Raw_data.csv"

# Read file while skipping non-numeric values
pressures = []
with open(file_path, "r") as f:
    for line in f:
        try:
            pressures.append(float(line.strip()))
        except ValueError:
            continue  # skip non-numeric values (like "*****")

pressures = np.array(pressures)

# ----------------------------
# Step 2: Convert pressure -> altitude
# ----------------------------
# Constants
P0 = 101325.0     # Pa (sea level standard pressure)
T0 = 288.15       # K (sea level standard temperature)
L = 0.0065        # K/m (temperature lapse rate)
R = 8.3144598     # J/(mol·K)
M = 0.0289644     # kg/mol
g = 9.80665       # m/s^2

# Barometric formula
altitude = (T0 / L) * (1 - (pressures / P0) ** ((R * L) / (g * M)))

# ----------------------------
# Step 3: Smooth data (moving average filter)
# ----------------------------
window = 5
altitude_smooth = np.convolve(altitude, np.ones(window)/window, mode='valid')

# ----------------------------
# Step 4: Calculate velocity
# ----------------------------
dt = 1  # 1 second interval between data points
velocity = np.gradient(altitude_smooth, dt)

time = np.arange(len(altitude_smooth))

# ----------------------------
# Step 5 & 6: Animate graphs
# ----------------------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 8))

ax1.set_title("Altitude vs Time")
ax1.set_xlabel("Time (s)")
ax1.set_ylabel("Altitude (m)")
line1, = ax1.plot([], [], 'b-', lw=2, label="Altitude")
ax1.legend()
ax1.grid(True)

ax2.set_title("Velocity vs Time")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Velocity (m/s)")
line2, = ax2.plot([], [], 'r-', lw=2, label="Velocity")
ax2.legend()
ax2.grid(True)

def init():
    line1.set_data([], [])
    line2.set_data([], [])
    return line1, line2

def update(frame):
    x = time[:frame]
    y1 = altitude_smooth[:frame]
    y2 = velocity[:frame]
    line1.set_data(x, y1)
    line2.set_data(x, y2)
    ax1.relim()
    ax1.autoscale_view()
    ax2.relim()
    ax2.autoscale_view()
    return line1, line2

ani = animation.FuncAnimation(fig, update, frames=len(time),
                              init_func=init, blit=True, interval=200)

plt.tight_layout()

plt.show()
