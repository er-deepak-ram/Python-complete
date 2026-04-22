i = 1
while i <= 10:
    print(i)
    i += 1      # In python i++ is not allowed. Either we can do i = i + 1 or i += 1 for incrementing by 1
print("ABC")

i = 10
while i >= 1:
    print(i)
    i -= 1

i = 3
while i <= 100:
    print(i)
    i += 3      # Incrementing by 3

num = 1234
while num != 0:
    print(num)
    num = int(num / 10) # num = num / 10 will return float value and the loop will go into infinite. That's why we
                        # have to typecase the expression into int by doing int(expression)