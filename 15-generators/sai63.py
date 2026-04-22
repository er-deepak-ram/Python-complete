def myrange(end, ini = 0, step = 1):
    i = ini
    while i < end:
        yield i
        i = i + step

for x in myrange(10):
    print(x)

for x in myrange(100, 50):
    print(x)

for x in myrange(500, 100, 7):
    print(x)