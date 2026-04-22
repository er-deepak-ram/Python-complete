def preventDivideByZero(func, a, b):
    def inner():
        if b == 0:
            print("Cannot divide by 0")
            return 0
        return func(a, b)
    return inner

def div(x, y):
    s = x / y
    return s

f = preventDivideByZero(div, 10, 2)
r = f()
print(r)

f = preventDivideByZero(div, 10, 0)
r = f()
print(r)
