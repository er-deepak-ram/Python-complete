def calculate(x, y):
    v = []
    v.append(x + y)
    v.append(x - y)
    v.append(x * y)
    v.append(x / y)
    return v

''' 
a, s, m, d = calculate(100, 200)    # It will return a tuple
print(a, s, m, d)
'''

r = calculate(100, 200)
for x in r:
    print(x)