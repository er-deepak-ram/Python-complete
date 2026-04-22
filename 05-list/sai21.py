# Iterating a list using for loop

a = [10, 20, 30, 40, 50]
for x in a:     # Here we don't have control over index, we can only access the value of list
    print(x)

a.append(11)
print(a)    # [10, 20, 30, 40, 50, 11]

a.insert(3, 100)
print(a)    # [10, 20, 30, 100, 40, 50, 11]

# a.append(10, 20, 30)    # TypeError: list.append() takes exactly one argument (3 given)

x = [11, 22, 33, 44, 55, 66, 77, 88]
for n in x:
    a.append(n)
print(a)    # [10, 20, 30, 100, 40, 50, 11, 11, 22, 33, 44, 55, 66, 77, 88]

a1 = [1, 2, 3, 4]
a1.extend(x)
print(a1)   # [1, 2, 3, 4, 11, 22, 33, 44, 55, 66, 77, 88]

a1.remove(55)
print(a1)   # [1, 2, 3, 4, 11, 22, 33, 44, 66, 77, 88]

a1.clear()
print(a1)   # []

# del a1
# print(a1)   # NameError: name 'a1' is not defined

y = []
for n in range(10):
    y.append(n)
print(y)    # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

y.clear()

for n in range(2, 200, 2):
    y.append(n)
print(y)    # Appending all even numbers from 2 to 198 in list y