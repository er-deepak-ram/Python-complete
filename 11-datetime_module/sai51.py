from datetime import date

d = date.today()
print(d)

d1 = date(2005, 5, 23)
print(d1)
print(d1.year)
print(d1.month)
print(d1.day)

d2 = date(day=23, year=2009, month=5)
print(d2)

# d3 = date()   date cannot be empty
# print(d3)