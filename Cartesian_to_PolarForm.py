# Converting Cartesian X+Yi to Polar Form r(cosTHETA+isinTHETA)

import math

x = 3
y = 4

# Calculating Magnitude
r = math.sqrt(x**2 + y**2)

# Calculating Angle
theta = math.degrees(math.atan2(y,x))

print(math.atan2(y,x))
print(f"Magnitude : {r}")
print(f"Angle : {theta}")
print(f"Polar form : {r}(cos{round(theta,2)} + isin{round(theta,2)})")