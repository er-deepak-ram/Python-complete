'''
Python allows us to define a function with default arguments, using keyword arguments and infinite number of arguments.
A function block is defined first, followed by the regular python script.
'''

def fn():
    print("Deepak Ram")

print("ABC") # Not a part of function

fn()
fn()
fn()

def fn(s1, s2):
    print(s1, s2)

fn("Deepak", "Ram")
fn(100, "Sai")
fn("Sai", 10.234)
fn(100, 200)