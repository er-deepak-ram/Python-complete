'''
__name__ is a special variable in Python. 
    1. Every python file(module) has a built in variable called __name__
    2. When a file is run directly, __name__ is set to '__main__'
    3. When a file is imported as a module, __name__ is set to the module's name
'''

def fn(fname, lname):
    print("First name:", fname)
    print("Last name:", lname)
    print("Current module in function:", __name__)

if __name__ == "__main__":      # Just to make sure that this block of code runs only when the script is executed directly, not when imported
    fn("Deepak", "Ram")
    print("Current module outside function:", __name__)