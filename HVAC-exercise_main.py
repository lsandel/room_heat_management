import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Calculate temperature fluctuations in a room (10x10x4) dependent on radiator heat and dispersion to the outside
# Can be assumed a window with constant solar radiation in the span of an hour. Window size 2x1m
# Bonus: design controller of air mass flow rate to keep temperature constant and show difference between temperature
# progress with constant airflow and with P controller in place to control airflow

# Constants
from HVAC_constants import *

# Functions
from Solar_Irradiance import irradiance
from HVAC_run import *

# Input temperature from user
T_set = 25; # User setpoint temperature

# Simulation time vector
time = np.linspace(0,time_end, length) # [min]

# solar irradiance changing in the day
I = irradiance(time, I_max)

# constant mass flow
m_dot = 0.06; # air ventilation mass [kg/s] 

# heat operating as faulty
Q_dot_rad0 = 1000; #[W]
randomness = np.random.rand(len(time));
Q_dot_rad = np.clip(Q_dot_rad0 * (randomness), 0,1000); # Ensure no negative values. Radiator power capped at 1 kW

# Temperature vector
T0 = 20; #Temperature Initial condition [°C]

# free response
T_free = run_sim_free(time, I, Q_dot_rad, T0, m_dot)

plt.figure(1)
plt.subplot(3,1,1)
plt.plot(time/60+8, T_free, label = "free")
plt.ylabel('Temperature [°C]')

# PID control
k_p = 1e-1;
k_i = 1e-3;

m_dot_control, T_control = run_sim_PI(time, T_set, k_p, k_i, I, Q_dot_rad, T0)

plt.plot(time/60+8, T_control, label = "PI")
plt.legend()

plt.subplot(3,1,2)
plt.plot(time/60+8, m_dot_control)
plt.ylabel('Ventilation [kg/s]')

plt.subplot(3,1,3)
plt.plot(time/60+8, Q_dot_rad)
plt.ylabel('Heater [W]')
plt.xlabel('Time of day [h]')
plt.show()
