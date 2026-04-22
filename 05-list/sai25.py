# ********** Slicing of list **********

a = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]
print(a)
print(a[5])

# slicing of a list
# Slicing is a technique in Python to extract a portion of a list (or any sequence like string, tuple) using index range
"Syntax: list_name[start : stop : step]"
print(a[5:])        # from 5th index to last
print(a[5:8])       # from 5th index to 7th index
print(a[:6])        # from beginning to 5th index
print(a[2:9:3])     # from 2nd index to 8th index with step of 3 [30, 60, 90]
print(a[-1])        # last element 150
print(a[-5:-1])     # from backside 5th index to last element (exclusive) [110, 120, 130, 140]
print(a[-13:-4])    # from backside 13th index till backside 5th index

a[6] = 1000
print(a)