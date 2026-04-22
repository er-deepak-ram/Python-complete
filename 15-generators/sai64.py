def mygen(n):
    i = 1
    term = 0
    while i <= n:
        yield term
        term = term * 2 + 1
        i += 1

for x in mygen(10):
    print(x, end=" ")       # 0 1 3 7 15 31 63 127 255 511

print()

def febo(n):
    i = 1
    f1, f2 = 0, 1
    while i <= n:
        f3 = f1 + f2
        yield f1
        f1, f2 = f2, f3
        i += 1

for x in febo(10):
    print(x, end=" ")