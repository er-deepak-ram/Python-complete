'''
A decorator is just a function that adds extra features or modifies the behaviour of another function without changing
its code

Till now we've been passing values to function as argument but now in Python we can pass a function to another function
'''
# The functions doing the real job

def add(x, y):
    s = x + y
    return s

def subs(x, y):
    s = x - y
    return s

def mult(x, y):
    s = x * y
    return s

def div(x, y):
    s = x / y
    return s

# The function taking or accepting reference of another function that will do the real business logic and values
# needed by that function

def calculate(fn, x, y):
    r = fn(x, y)
    return r

# ##################
r = calculate(add, 10, 20)
print("Addition:", r)

r = calculate(subs, 10, 20)
print("Substraction:", r)

r = calculate(mult, 10, 20)
print("Multiplication:", r)

r = calculate(div, 10, 20)
print("Division:", r)