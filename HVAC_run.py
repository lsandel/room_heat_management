# Function to run different simulation scenarios, from free temperature response to PI controller
import numpy as np
from HVAC_constants import *

def run_sim_free(time, I, Q_dot_rad, T0, m_dot_air0):

    # Array initialization
    T = np.zeros(len(time)) # temperature array [°C]
    T[0] = T0
    m_dot_air = m_dot_air0*np.ones(len(time)) # mass air flow array [kg/s]
    sum_T = 0 # integrator parameter of PI

    for i in range(len(time)-1):
        Q_dot_vent = m_dot_air[i]*c_p*(T_out - T[i])
        Q_dot_cond = UA*(T_out-T[i]);
        Q_dot_solar_w = A_glass*tau_g*I[i]; #[W]
        delta_t = (time[i+1]-time[i])*60
        deltaT = (Q_dot_vent+Q_dot_cond+Q_dot_solar_w+Q_dot_rad[i])/C*delta_t;
        T[i+1] = T[i] + deltaT;

    return T

def run_sim_PI(time, T_ref, k_p, k_i, I, Q_dot_rad, T0):
    T = np.zeros(len(time)) # temperature array [°C]
    T[0] = T0
    
    sum_T = 0
    m_dot_air = np.zeros(len(time)) # mass air flow array [kg/s]
    airflow_max = 1

    for i in range(len(time)-1):    
        
        # control input
        m_dot_air[i] = max(min((T[i]-T_ref)*k_p + sum_T*k_i,airflow_max),-airflow_max)
        sum_T = sum_T + T[i]-T_ref
        
        # simulation
        Q_dot_vent = m_dot_air[i]*c_p*(T_out - T[i])
        Q_dot_cond = UA*(T_out-T[i]);
        Q_dot_solar_w = A_glass*tau_g*I[i]; #[W]
        delta_t = (time[i+1]-time[i])*60
        deltaT = (Q_dot_vent+Q_dot_cond+Q_dot_solar_w+Q_dot_rad[i])/C*delta_t;
        T[i+1] = T[i] + deltaT;

    return m_dot_air, T