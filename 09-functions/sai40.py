def fn(x, y, **abcd):
    print(f"X = {x}, Y = {y}")
    print("KWARGS =", abcd)

    for s, p in abcd.items():
        print(s, p)

# Both will work
fn(x=100, y=200, z=300, a=1111, b=2222, c=3333)
fn(1000, 2000, z=111, a=111, b=222, c=333)