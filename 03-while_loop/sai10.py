# Facorial of a number by 1 * 2 * 3 * 4 * 5 ....

num = int(input("Enter a number: "))
i = fact = 1
while i <= num:
    fact = fact * i
    i += 1

print(f"Factorial of {num} is {fact}")
