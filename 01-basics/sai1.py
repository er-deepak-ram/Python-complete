""" This is my first program in Python """

x = 1000
print(x)
print(type(x))  # <class 'int'>

x = 10.234
print(x)
print(type(x))  # <class 'float'>

x = "Deepak Ram"
print(x)
print(type(x))  # <class 'str'>

x = 10 + 20j
print(x)
print(type(x))  # <class 'complex'>

# print(y)        # Error: NameError: name 'y' is not defined

# Multiline string can be created between ''' ''' or """ """
y = '''Deepak Ram
Nagpur
Python          
Java
JavaScript'''
print(y)
print(type(y))  # <class 'str'>