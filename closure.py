#A closure in Python is a function that remembers the variables from the scope in which it was created, even after that scope has finished executing.

def outer_function(msg):
    def inner_function():
        print("Message:", msg)
    return inner_function

# Create a closure
hello = outer_function("Hello World")
hello()