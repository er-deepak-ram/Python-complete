def outer():
    print("Inside the outer function")
    def inner():
        print("Inside the inner function")
    inner()     # outer function making call to inner function

outer()
# inner()   # error