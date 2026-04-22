lastdate = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

a1 = [10, 20, 30, 40]
a2 = [11, 22, 33]
a3 = a1 + a2
print(a3)       # [10, 20, 30, 40, 11, 22, 33]

a4 = a1 * 10    # contents of a1 will be repeated 10 times
print(a4)

print("Tuple:")
a1 = (10, 20, 30, 40)
a2 = (11, 22, 33)
a3 = a1 + a2
print(a3)       # (10, 20, 30, 40, 11, 22, 33)

a4 = a1 * 10    # same as * 10 behaved in list
print(a4)

# List
a = []
print(a)    # []
b = ()
print(b)    # ()

a = [10]
print(a)    # [10]

b = (10)
print(b)    # 10 -> Not a tuple
print(type(b))  # <class 'int'>

b = (10, )  # single element tuple will have ,
print(b)    # (10,)
print(type(b))  # <class 'tuple'>

a = list([10, 20, 30, 40, 50])  # () will also work
# a = list((10, 20, 30, 40, 50)) # like this
print(a)

b = tuple((11, 22, 33, 44))
print(b)

print(lastdate)
newlastdate = list(lastdate)
newlastdate[1] = 29
lastdate = tuple(newlastdate)
print(lastdate)
print(type(lastdate))
print(newlastdate)
print(type(newlastdate))