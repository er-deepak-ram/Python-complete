def calculate(x, y):
    a = x + y
    s = x - y
    m = x * y
    d = x / y
    return (a, s, m, d)

a, s, m, d = calculate(100, 200)
print("Addition:", a)
print("Subtraction:", s)
print("Multiplication:", m)
print("Division:", d)