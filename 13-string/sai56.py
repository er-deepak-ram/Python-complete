s = "deepak ram"
print(s.capitalize())   # Deepak ram
s1 = s.capitalize()
print(s)        # deepak ram
print(s1)       # Deepak ram

s1 = s.center(20)
print(s, s1, s)      # deepak ram      deepak ram      deepak ram
print(len(s))   # 10
print(len(s1))  # 20

s = """I stayed in Nagpur. Nagpur is famous for 
its oranges. Nagpur has a zero mile"""
r = s.count("Nagpur")
print("Nagpur occurs", r, "times")   # Nagpur occurs 3 times

r = s.count("Nagpur", 25)
print("Nagpur occurs", r, "times from index 25")   # Nagpur occurs 1 times from index 25

r = s.endswith("mile")
print("Does the string end with 'mile'?", r)   # Does the string end with 'mile'? True

r = s.find("Nagpur")
print("The first occurrence of 'Nagpur' is at index", r)   # The first occurrence of 'Nagpur' is at index 12

r = s.index("Nagpur")   # If not found, it raises ValueError
print("R = ", r)   # R =  12

s = "adf83"
r = s.isalnum()
print("Is the string alphanumeric?", r)   # Is the string alphanumeric? True

s = "adsf"
r = s.isascii()
print("Is the string ASCII?", r)   # Is the string ASCII? True

s = "sed88hg"
r = s.isidentifier()
print("Is the string a valid identifier?", r)   # Is the string a valid identifier? True

s = "adsf\nty"
r = s.isprintable()
print("Is the string printable?", r)   # Is the string printable? False

s = "Constructor In Python"
r = s.istitle()
print("Is the string in title case?", r)   # Is the string in title case? True

s1 = s.lower()
print(s)
print(s1)

s = """I stayed in Nagpur. Nagpur is famous for 
its oranges. Nagpur has a zero mile"""
s1 = s.partition("Nagpur") # returns a tuple (before, separator, after)
print(s1)

s1 = s.replace("Nagpur", "Pune")
print(s1)

s1 = s.split()  # splits on whitespace by default
print(s1)

for x in s1:
    print(x)

s1 = s.split("an")
print(s1)

s1 = s.splitlines()
print(s1)
for x in s1:
    print(x)