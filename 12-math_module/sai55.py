import math

num = 25
r = math.sqrt(num)
print(f"The square root of {num} is {r}")

num = 5
r = math.factorial(num)
print(f"The factorial of {num} is {r}")

a = [11, 20, 22, 24, 25, 70]
print(sum(a))   # Not a math module function, but a built-in function in Python
print(math.fsum(a))  # math.fsum() is a function in the math module that provides a more accurate floating-point sum of the values in the iterable.

r = math.pow(2, 6)
print(f"The result of 2 raised to the power of 6 is {r}")

r = 1234 % 10
print(f"The last digit of 1234 is {r}")

r = 1234 % 2.3
print(r)
r = math.fmod(1234, 2.3)    # Does the same thing but fmod() is part of math module
print(r)

r = math.gcd(15, 45)
print(f"The greatest common divisor of 15 and 45 is {r}")
r = math.gcd(20, 70)
print(r)        # 10
r = math.gcd(13, 40)
print(r)        # 1

x = 123.7456
r = math.ceil(x)
print("x:", x)
print("Ceiling of x:", r)   # 124

r = math.floor(x)
print("Floor of x:", r)     # 123

print("Rounded x:", round(x))    # 124 Not a math module function, but a built-in function in Python

ang = 45 # degrees
ang = math.radians(ang)  # Convert degrees to radians
r = math.sin(ang)
print("Sine of 45 degrees:", r)     # 0.7071067811865476
r = math.asin(r)
ang = math.degrees(r)  # Convert radians back to degrees
print("Inverse sine of 0.7071067811865476:", ang)   # 45.0
'''
r = math.cos(ang)
print("Cosine of 45 degrees:", r)   # 0.7071067811865476
r = math.tan(ang)
print("Tan of 45 degrees:", r)   # 0.9999999999999999
'''

rad = 123.928
print("Pi value:", math.pi)   # 3.141592653589793
area = math.pi * math.pow(rad, 2)
print(f"The area of a circle with radius {rad} is {area}")
print(math.e)   # 2.718281828459045