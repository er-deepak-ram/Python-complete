def verify(func):
    def perform(a, b):
        if b == 0:
            print("Cannot divide by 0")
            return 0
        return func(a, b)
    return perform

@verify
def div(x, y):
    s = x / y
    return s

r = div(10, 2)
print(r)

r = div(10, 0)
print(r)

'''
@verify             Python calls verify(div), returns perform
div = perform       div is now the wrapper
div(10, 2)          Calls perform(10, 2) → delegates to original div
div(10, 0)          Calls perform(10, 0) → hits the guard, returns 0
'''
