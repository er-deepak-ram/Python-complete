# Sum of all elements in a list using lambda function and reduce() function

from functools import reduce

li = [5, 8, 10, 20, 50, 100]
sum = reduce(lambda x, y: x +y, li)
print(sum)