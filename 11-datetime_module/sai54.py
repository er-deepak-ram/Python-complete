from datetime import *

d1 = date(2020, 10, 22)
d2 = date(2026, 6, 10)
d = d2 - d1
print(d)        # 2057 days, 0:00:00
print(type(d))  # <class 'datetime.timedelta'>

d3 = datetime(2026, 2, 10, 10, 20, 30)
d4 = datetime(1996, 10, 4, 20, 10, 30)
d5 = d3 - d4
print(d5)       # 10720 days, 14:10:00
d6 = d4 - d3
print(d6)       # -10721 days, 9:50:00

# d = d2 - d4     # error: unsupported operand type(s) for -: 'datetime.date' and 'datetime.datetime'

t1 = time(10, 20, 30)
t2 = time(20, 30, 40)
# t = t2 - t1     # error: unsupported operand type(s) for -: 'datetime.time' and 'datetime.time'

td1 = timedelta(days=10, hours=5, minutes=20)
td2 = timedelta(days=20, hours=10, minutes=30)
td3 = td2 - td1
print(td3)      # 10 days, 5:10:00

td4 = timedelta(weeks=2, days=10)
td5 = timedelta(weeks=1, days=3)
td6 = td4 - td5
print(td6)      # 14 days, 0:00:00