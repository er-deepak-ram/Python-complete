def printWithPadding(func):
    def inner():
        print("* * * * *", end=" ")
        func()
        print("* * * * *")
    return inner

def fn():
    print("Deepak Ram", end=" ")

f = printWithPadding(fn)
f()