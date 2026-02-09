import math

angle_degrees = int(input("input a number: "))
angle_radians = math.radians(angle_degrees)

sine_value = math.sin(angle_radians)
cosine_value = math.cos(angle_radians)
tangent_value = math.tan(angle_radians)

print(f"The sine of {angle_degrees} degrees is: {sine_value}")
print(f"The cosine of {angle_degrees} degrees is: {cosine_value}")
print(f"The tangent of {angle_degrees} degrees is: {tangent_value}")