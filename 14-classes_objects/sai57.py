# Python program to demonstrate use of lambda() function with map() function

animals = ['dog', 'cat', 'parrot', 'rabbit']

# Here we intend to change all animals to upper case and return the same

uppered_animals = list(map(lambda animal: animal.upper(), animals))

print(uppered_animals)

# map syntax: map(function, iterable)
#   It applies a function to every element of the iterable and returns a map object (which is an iterator). 
#   To get a list from the map object, we can use the list() function.

# Lambda function:
# Syntax:
#   lambda <parameter(s)> : <expression to return>