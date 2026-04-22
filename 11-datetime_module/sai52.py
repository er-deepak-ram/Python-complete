from datetime import time

t = time(20, 20, 30)
print(t)        # hh:mm:ss
print(type(t))  # <class 'datetime.time'>

print(t.hour)
print(t.minute)
print(t.second)
print(t.microsecond)

t1 = time(minute=22, second=45, hour=6)
print(t1)

t2 = time()     # time can be empty
print(t2)       # 00:00:00