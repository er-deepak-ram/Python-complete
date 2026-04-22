# Varying number of arguments
# a is in the form of tuple

def fn(*a):     # *a can receive any number of arguments. a is in the form of tuple
    print(a)    # (10,)     (10, 20)        (11, 22, 33)
    for x in a:
        print(x)

fn(10)
fn(10, 20)
fn(11, 22, 33)