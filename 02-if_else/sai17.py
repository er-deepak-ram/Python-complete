# ********** Conditional Expression **********
# EXECUTE_STATEMENT_A if condition else EXECUTE_STATEMENT_B

age = int(input("Enter your age: "))

print("You can Vote") if age >= 18 else print("You are minor, so you cannot vote")