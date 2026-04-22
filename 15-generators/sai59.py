def fn():
    print("Inside the function")

fn()    # Calling the function
f = fn  # Assigning the function reference into f
print(type(f))      # <class 'function'>
f()