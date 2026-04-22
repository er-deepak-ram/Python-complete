# ********** Using slicing to replace block of elements **********
a = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]

a[6:10] = [11, 22, 33, 44]    # Replaces 70, 80, 90, 100 with 11, 22, 33, 44
print(a)

a[6:12:2] = [100, 200, 300]    # Replaces 11, 33, 110 with 100, 200, 300
print(a)