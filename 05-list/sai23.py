# 2D List

a = [
    [10, 20, 30, 40],
    [50, 60, 70, 80, 11, 22, 33],
    [90, 100, 110, 120, 130]
]
print(a)
print(type(a))
print(len(a))   # 3
print(a[0])     # 0th row [10, 20, 30, 40]
print(a[0][1])  # 20 (0th row and 1st column)

print("============")

i = 0
j = 0
while i < len(a):
    j = 0
    while j < len(a[i]):
        print(a[i][j], end=" ")
        j += 1
    i += 1
    print()    # To print in new line after each row

print("============")

for row in a:
    for clm in row:
        print(clm, end = " ")
    print()    # To print in new line after each row

a = [
    [10, [ 11, 22, 33], 30, 40 ],
    [50, [ 1, 2, 3, 4], 60, 70, 80 ],
    [90, 100, 110, [ 111, 222, 333 ], 120]
]

print(a)