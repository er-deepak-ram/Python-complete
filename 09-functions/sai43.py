a = [10, 20, 30, 40, 50]

for x in a:
    x = x + 100
print(a)    # Original
#######################################
i = 0
while i < len(a):
    a[i] = a[i] + 100
    i += 1
print(a)    # Updated
#######################################

def fn(a):
    i = 0
    while i < len(a):
        a[i] = a[i] + 100
        i += 1

b = [10, 20, 30, 40, 50]
print("array before calling the function:",b)   # [10, 20, 30, 40, 50]
fn(b)
print("array after calling the function:",b)    # [110, 120, 130, 140, 150]

'''
CONCLUSION:
Here we are passing or giving the reference of list b. So a and b both will refer to the same list.
Name of the list itself refers to the address of the 1st element as it was in arrays in C language.
'''