def generateTable(num):
    v = 1
    while v <= 10:
        yield v * num
        v += 1

for x in generateTable(5):
    print(x)