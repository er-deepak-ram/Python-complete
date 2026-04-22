def summ(a, b):
    s = a + b
    return s

r = summ(100, 200)
print(r)

r = summ(10.234, 20.234)
print(r)

r = summ("Deepak ", "Ram")
print(r)

# r = summ("Sai", 100)    # ERROR: TypeError: can only concatenate str (not "int") to str
r = summ(10, 20.34)
print(r)