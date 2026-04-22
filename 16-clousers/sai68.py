def outer(x, y):
    a = 100
    b = 200
    print("Inside the outer function", x, y)
    print(a, b)
    def inner():
        print("Inside the inner function", x, y)
        a = 1
        b = 2
        a = a + 1000
        b = b + 1000
        print(f"a = {a} b = {b}")   # inner
    inner()

outer(10, 20)