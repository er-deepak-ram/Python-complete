from datetime import datetime

d = datetime.now()
print(d)        # 2026-04-19 16:23:53.543856
print(type(d))  # <class 'datetime.datetime'>

d1 = datetime(2023, 5, 20)
print(d1)

d2 = datetime(2023, 5, 20, 10)
print(d2)

d3 = datetime(2023, 5, 20, 10, 2)
print(d3)

d4 = datetime(2023, 5, 20, 10, 2, 50)
print(d4)

d5 = datetime(2023, 5, 20, 10, 2, 50, 32345)
print(d5)

print(d5.year)
print(d5.month)
print(d5.day)
print(d5.hour)
print(d5.minute)
print(d5.second)
print(d5.microsecond)