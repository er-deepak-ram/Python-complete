x = "Sai"
y = "Sai"

if x == y:
    print("x and y are same")
else:
    print("Mismatch")

# Output: x and y are same (As contents are same, x == y will return true)
''' NOTE: Here both x and y will be pointing to different objects, even if the string content are kept same while
        initialization'''