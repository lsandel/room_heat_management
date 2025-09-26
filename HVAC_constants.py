# Program constants

# environment and room constants
rho_air = 1.2; # [kg/m^3]
V = 10*10*4; # room volume [m^3]
c_p = 1005; # specific heat of air [J/(kg*K)]
T_out = 20; # outside air temperature in normal conditions [°C]
UA = 0.5*10*4; # wall heat conductance [W/K]
I0 = 400; # transmittivity of the sun at 14 on autumn day in CH [W/m^2]
tau_g = 0.8; # how much solar intensity passes through window [-]
A_glass = 4*1.5; # [m^2]
C = rho_air*V*c_p; #thermal capacitance of air in the room [W/K]
I_max = 800; # max solar irradiance in day [W/m^2]

# simulation time
time_end = 12*60; #[min]
length = 12*60*6+1 # amount of timesteps
time_step = 60; #[seconds]