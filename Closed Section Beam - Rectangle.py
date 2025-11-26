#   Rectangle Sides
#           1
#      __________
#     |          |
#   2 |          | 3
#     |__________|
#           4

#  Inputs:
s1 = 1  #  length of side 2 in mm
s2 = 1  #  length of side 1 in mm
t1 = 1  #  thickness of side 1 in mm
t2 = 4  #  thickness of side 2 in mm
t3 = 2  #  thickness of side 3 in mm
t4 = 5  #  thickness of side 4 in mm
G = 1  #  Shear Modulus in MPa
T = 1  #  Applied Torque in N*mm
L = 1  #  Length of beam OR point on beam in mm

#what the code does
A = s1*s2  #  calculate the area of the section
li = (1/G)*((s1/t1)+(s2/t2)+(s2/t3)+(s1/t4))  #  computes the relevant line integral
GJ = (4*A)/li  #  Computes the torsional rigidity of the section
q_closed = T/(2*A)  #  Computes the shear flow of the closed section
dtheta = T/GJ  #  Computes the rate of twist for the beam
theta = dtheta*L  #  Computes the angle of twist at beam length "L"
t_min = min([t1, t2, t3, t4])  #  Finds the thickness with the smallest magnitude
tau_max = q_closed/t_min

#  Outputs
print("The torsional rigidity of the section is", GJ, "N*mm^2")
print("The shear flow of the closed section is", q_closed, "N/mm")
print("The maximum shear stress in the closed section is", tau_max, "MPa")
print("The rate of twist in the beam is", dtheta, "rad/mm")
print("The angle of twist at length", L, "mm is", theta, "radians")

