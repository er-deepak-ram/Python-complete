def printWithPadding(func):
    def inner():
        print("* * * * *", end=" ")
        func()
        print("* * * * *")
    return inner

@printWithPadding
def fn():
    print("Deepak Ram", end=" ")

fn()