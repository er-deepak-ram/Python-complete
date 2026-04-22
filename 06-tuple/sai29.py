'''
A tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.
    1. Tuples are ordered (indexable)
    2. Immutable
    3. Tuples allow duplicate values
    4. Tuples can be nested
    5. Tuples are faster than lists

'''
# Creating a tuple
a = (10, 20, 30, 40, 50, 60, 70)
print(a)
print(type(a))      # <class 'tuple'>

i = 0
while i < len(a):
    print(a[i])
    i += 1

for x in a:
    print(x)

print(a[:5])
print(a[2:])
print(a[2:6])
print(a[-1])
print(a[-5:-2])
print(a[-2:-6:-1])      # (60, 50, 40, 30)

# a.append(200) # error: AttributeError: 'tuple' object has no attribute 'append'
# a[i] = 200      # error: TypeError: 'tuple' object does not support item assignment