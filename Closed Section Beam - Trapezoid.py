#   Trapezoid Sides
#          1
#       _______
#      /   |   \
#  2  /    |    \  3
#    /     | h   \
#   /______|______\
#         4

#  Inputs
s1 = 1  #  length of side 1 in mm
s2 = 1  #  length of side 2 in mm
s3 = 1  #  length of side 3 in mm
s4 = 1  #  length of side 4 in mm
t1 = 1  #  thickness of side 1 in mm
t2 = 1  #  thickness of side 2 in mm
t3 = 1  #  thickness of side 3 in mm
t4 = 1  #  thickness of side 4 in mm
h = 1  #  height of trapezoid in mm
G = 1  #  Shear Modulus in MPa
T = 1  #  Applied Torque in N*mm
L = 1  #  Length of beam OR point on beam in mm

#  what the code actually does
A = ((s1+s4)/2)*h  #  computes the area of the closed section
li = (1/G)*((s1/t1)+(s2/t2)+(s3/t3)+(s4/t4))  #  computes the relevant line integral
GJ = (4*A)/li  #  computes the torsional rigidity of the section
q_closed = T/(2*A)  #  computes the shear flow of the closed section under given torque
dtheta = T/GJ  #  computes the rate of twist of the beam
theta = dtheta*L  #  computes the angle of twist of the beam at a given length "L"
t_min = min([t1, t2, t3, t4])  #  finds the smallest thickness
tau_max = q_closed/t_min  #  computes the maximum shear stress

#  Outputs
print("The torsional rigidity of the section is", GJ, "N*mm^2")
print("The shear flow of the closed section is", q_closed, "N/mm")
print("The maximum shear stress in the closed section is", tau_max, "MPa")
print("The rate of twist in the beam is", dtheta, "rad/mm")
print("The angle of twist at length", L, "mm is", theta, "radians")