# Function to simulate the solar irradiance from a west exposed from 8 AM to 8 PM
# Inputs are time (seconds), I_max (W/m^2), sunrise time (hour), sunset time (hour)
import numpy as np

def irradiance(time, I_max):
    
    I = I_max*np.sin(np.pi/(12*60)*(time-2)); # peak irradiance is at 12, sunrise at 6 AM and sunset at 6 PM

    return I