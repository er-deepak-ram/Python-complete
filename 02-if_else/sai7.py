per = 78

# Best way to put such condition. Only the matching condition will be executed & rest are ignored or skipped

if per >= 75:
    print("Distinction")
elif per >= 60 and per < 75:
    print("First class")
elif per >= 45 and per < 60:
    print("Second class")
else:
    print("Third class")