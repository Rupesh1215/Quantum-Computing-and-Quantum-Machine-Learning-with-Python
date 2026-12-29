# Converting Polar form to Cartesian Form

import math

r = 5
theta = 53.13010235415598
theta_rad = math.radians(theta)

x = r * math.cos(theta_rad)
y = r * math.sin(theta_rad)

print(f"Cartesian Form : {x} + i{y}")
