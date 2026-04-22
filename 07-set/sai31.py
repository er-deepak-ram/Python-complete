# set - Unordered collection of elements

a = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110}
print(a)        # will be printed in unordered way
print(type(a))  # <class 'set'>

# print(a[0])     # error: TypeError: 'set' object is not subscriptable

for x in a:
    print(x)

'''
Will not work in set
i = 0
while i < len(a):
    print(a[i])
    i += 1

a.append(11)
print(a)
'''