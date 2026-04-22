# Facorial of a number by ... 5 * 4 * 3 * 2 * 1

num = int(input("Enter a number: "))
fact = 1
while num >= 1:
    fact = fact * num
    num -= 1

print("Factorial =",fact)