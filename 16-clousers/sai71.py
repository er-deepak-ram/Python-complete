def multiplier(x):
    def multiply(y):
        z = x * y
        return z
    return multiply

mult = multiplier(5)
r = mult(3)
print(r)    # 15

i = 1
while i <= 10:
    r = mult(i)
    print(r)    # table of 5
    i += 1

mult = multiplier(10)
r = mult(3)
print(r)    # 30

i = 1
while i <= 10:
    r = mult(i)
    print(r)    # table of 10
    i += 1