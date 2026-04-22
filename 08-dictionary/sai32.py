# A dictionary in Python is an unordered, mutable collection of key-value pairs
# Dictionary will not allow duplicate keys

a = {"name": "Ramesh", "age": 28, "basic_sal": 123456}
print(a)
print(type(a))
print(a["name"])    # Ramesh
a["name"] = "Suresh"
a["designation"] = "Manager"    # Adding a new item (key:value)

a["designation"] = 987 # allowed
print(a)
print(type(a))
# print(a["Name"])  # error: KeyError: 'Name'

car = {"company": "Volkswagen", "model": "Virtus", "year": 2024, "colors": ["White", "Black"]}
print(car["company"])
print(car["model"])
print(car["year"])
print(car["colors"])

''' works
a = {10:20, 30:40, 50:60}
print(a)
'''
for x in car:
    print(x)    # keys

for x in car:
    print(car[x])   # values

for x in car.keys():
    print(x)        # keys

for x in car.values():
    print(x)        # values

for x, y in car.items():
    print(f"key: {x}, value: {y}")

car["model"] = "Polo GT"
print(car)

# updating existing key
car.update({"model": "Golf GTI", "year": 2026})

# Adding a new item
car.update({"electric": False})
print(car)

x = car.pop("electric")     # Remove the key-value pair and return the key
print(x)
print(car)

x = car.popitem()       # Remove the last item & return it as a tuple
print(x)
print(car)

del car["year"]
print(car)

del car
# print(car)

# Creation of a dictionary using dict() constructor
a = dict(name="Ramesh", age=30) # double quotes for keys not required in dict constructor
print(a)