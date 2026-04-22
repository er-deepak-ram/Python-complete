def fn(a, b, *c):       # Minimum arguments -> 2, Maximum -> any value
    print("a:", a)
    print("b:", b)
    print("c:", c)

fn(10, 20)
fn(10, 20, 30)
fn(11, 22, 33, 44, 55, 66, 77)