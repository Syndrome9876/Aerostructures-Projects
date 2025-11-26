from math import pi

#  Inputs
r = 1  #  radius of the circle in mm
t = 1  #  thickness of section in mm
T = 1  #  Applied Torque in N*mm
G = 1  #  Shear Modulus in MPa
L = 1  #  Length of beam OR point on beam in mm

#  what the code actually does
A = pi*(r**2)  #  computes the area of the section
li = (1/(G*t))*(2*pi*r)  #  computes the relevant line integral
GJ = (4*A)/li  #  computes the torsional rigidity of the section
q_closed = T/(2*A)  #  computes the shear flow of the closed section
dtheta = T/GJ  #  computes the rate of twist of the beam
theta = dtheta*L  #  computes the angle of twist of the beam at length "L"
t_min = t  #  finds the minimum thickness in the section
tau_max = q_closed/t_min  #  computes the maximum shear stress in the section

#  Outputs
print("The torsional rigidity of the section is", GJ, "N*mm^2")
print("The shear flow of the closed section is", q_closed, "N/mm")
print("The maximum shear stress in the closed section is", tau_max, "MPa")
print("The rate of twist in the beam is", dtheta, "rad/mm")
print("The angle of twist at length", L, "mm is", theta, "radians")