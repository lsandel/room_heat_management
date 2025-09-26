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

# Input temperature from user
T_set = 25; # User setpoint temperature

# Simulation time vector
time = np.linspace(0,length,time_end*60)

# solar irradiance changing in the day
I = irradiance(time, I_max)

# Temperature vector
T0 = 20; #Temperature Initial condition [°C]
T = np.zeros(len(time));
T[0] = T0;

T_free = T;
T_control = T;

# constant mass flow
m_dot = 0.06; # air ventilation mass [kg/s] 
m_dot_control = m_dot;

# heat operating as faulty
Q_dot_rad0 = 200; #[W]
freq = 1/180;  # ~ one cycle per 30 min
noise = 5;    # noise amplitude
oscillation = np.sin(2 * np.pi * freq * time);
randomness = noise * (np.random.rand(len(time)) - 0.5);
Q_dot_rad = Q_dot_rad0 * (0.5 + 0.5 * oscillation + randomness);

# Ensure no negative values
Q_dot_rad = np.clip(Q_dot_rad, 0,1000);


# free response
for i in range(len(time)-1):
    Q_dot_vent = m_dot*c_p*(T_out-T[i]);
    Q_dot_cond = UA*(T_out-T[i]);
    Q_dot_solar_w = A_glass*tau_g*I[i]; 
    deltaT = (Q_dot_vent+Q_dot_cond+Q_dot_solar_w+Q_dot_rad[i])/C*time_step;
    T_free[i+1] = T_free[i] + deltaT;

plt.figure(1)
plt.subplot(3,1,1)
plt.plot(time/60+8, T_free, label = "free")
plt.ylabel('Temperature [°C]')

# PID control
k_p = 1e-3;
sum_T = 0;
k_i = 5e-5;

m_dot_control = np.zeros(len(time));

for i in range(len(time)-1):
    Q_dot_vent = m_dot*c_p*(T_out-T[i]);
    Q_dot_cond = UA*(T_out-T[i]);
    Q_dot_solar_w = A_glass*tau_g*I[i]; #[W]
    deltaT = (Q_dot_vent+Q_dot_cond+Q_dot_solar_w+Q_dot_rad[i])/C*time_step;
    T_control[i+1] = T_control[i] + deltaT;
    m_dot_a = (T[i+1]-T_set)*k_p + sum_T*k_i;
    m_dot = max(min(m_dot_a,1),0);
    sum_T = sum_T + T[i+1]-T_set;
    
    m_dot_control[i] = m_dot;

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
