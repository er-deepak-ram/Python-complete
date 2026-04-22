def fn():
    v = 1
    while v <= 10:
        yield v * 2
        v += 1

r = fn
for x in r():       # Generator behaving like iterator
    print(x)