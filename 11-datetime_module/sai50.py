'''
datetime module mainly supports following classes
    1. date
    2. time
    3. datetime
    4. timedelta

    These classes can be used to represent date, time as well as a difference between them using timedelta.
'''

import datetime

# print(dir(datetime))    # To know the contents of a module

d = datetime.date.today()   # today() will return object of date populated with system's current date
print(d)        # 2026-04-19 (yyyy-mm-dd)
print(type(d))  # <class 'datetime.date'>
print(d.year)
print(d.month)
print(d.day)