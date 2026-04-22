x = 10 + 20j
y = 30 + 40j

z = x + y       # Arithmatic operations on complex numbers
print(z)        # (40+60j)

z = x - y
print(z)        # (-20-20j)

z = x * y
print(z)        # (-500+1000j)

z = x / y
print(z)        # (0.44+0.8j)

a = 10; b = 20
print(a,b)      # 10 20 => printing multiple variables in single print()

a, b = 100, 200 # Value assignment in multiple variables in single line
print(a,b)      # 100 200

print(a, b, "Deepak Ram", "Python")

# sep and end are some parametes of print(), having default <space> and \n as default values
print(a, b, "Deepak Ram", "Python", sep=" - ", end=' ')
print("ABC")

print(a, b)     # 100 200
a, b = b, a
print(a, b)     # 200 100
print("Value of A =", a, "Value of B =",b)  # Value of A = 200 Value of B = 100
print("Summation =", a+b)       # Summation = 300

c = a + b       # primary + which adds two numberic values
print(c)

s1 = "Deepak Ram"
s2 = "Nagpur"
s3 = s1 + s2    # Overloaded + which joins two strings
print(s3)       # Deepak RamNagpur

# s3 = s1 + a     # error => TypeError: can only concatenate str (not "int") to str
print(s3)
