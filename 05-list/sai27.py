a = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]

b = a   # both a and b point to the same list in memory
print(b)
a[0] = 1000
print(a)
print(b)

c = a.copy()   # creates a new list in memory with same elements
a[0] = 1111
print(a)
print(c)    # c is not affected by change in a