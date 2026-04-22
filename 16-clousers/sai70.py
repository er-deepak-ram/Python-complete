def outer():
    print("Inside the outer function")
    def inner():
        print("Inside the inner function")
    return inner

f = outer()
f()     # inner function get called