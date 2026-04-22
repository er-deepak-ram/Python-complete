def fn(**kwargs):           # Due to **kwargs, fn() will accept dictionary as argument
    print("KWARGS =", kwargs)
    for s in kwargs:
        print(s)
    for s in kwargs:
        print(kwargs[s])
    for s, p in kwargs.items():
        print(s, p)

fn(x = 100, y = 200, z = 300, a = 1111, b = 2222, c = 3333)     # While calling the func we are passing a dict