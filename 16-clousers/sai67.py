def outer(x, y):
    print("Inside the outer function", x, y)
    def inner():
        print("Inside the inner function", x, y)    # Inner function able to access parameter variables
    inner()

outer(10, 20)