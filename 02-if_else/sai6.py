per = 70

# A better way to put such condition using if-else
if per >= 75:
    print("Distinction")
else:
    if per >= 60 and per < 75:
        print("First class")
    else:
        if per >= 45 and per < 60:
            print("Second class")
        else:
            print("Third class")