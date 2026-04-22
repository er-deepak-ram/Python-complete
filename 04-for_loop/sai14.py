for i in range(100):    # from 0 to 100 (exclusive). i.e. 0 to 99
    print(i)

'''
range(stop)
range(start, stop)
range(start, stop, step)

start -> (optional) default is 0
stop  -> (required) exclusive
step  -> (optional) difference between each number, default is 1
'''
for i in range (1, 101):
    print(i)

for i in range(60, 100, 3):
    print(i)

for i in range(100, 60, -3):
    print(i)