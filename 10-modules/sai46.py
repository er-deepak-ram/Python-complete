from myfirstmodule import display, emp, a

display("Nutan", "Mehta")

for x in emp:
    print(emp[x])

a = [11, 22, 33, 44, 55]    # Same name list in this module
print("List:",a)    # [11, 22, 33, 44, 55]
print("List:",a)    # [11, 22, 33, 44, 55]

# Same name list of this module will override the visibility of the list imported from other module.