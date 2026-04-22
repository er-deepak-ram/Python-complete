# How to access each element of a list with dimension more than 1

a = [
    [10, [ 11, 22, 33], 30, 40 ],
    [50, [ 1, 2, 3, 4], 60, 70, 80 ],
    [90, 100, 110, [ 111, 222, 333 ], 120]
]

''' Every [] operator drops you one level deeper into the nesting. This list is 3 levels deep at most
outer list -> row -> inner list so you never need more than 3 indexes for this list. '''

for row in a:
    for element in row:
        if type(element) == list:
            for x in element:
                print(x, end=" ")
        else:
            print(element, end=" ")
    print()    # To print in new line after each row