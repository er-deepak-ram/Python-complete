# input() function will always return a string value

num = input("Enter the number")
print(num)
print(type(num))        # <class 'str'>

num = int(input("Enter the number "))
print(num)
print(type(num))        # <class 'int'>

num = 33
s = str(num)
print(s)