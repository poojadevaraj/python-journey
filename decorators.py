#Decorators modify or enhance functions without changing their source code.
def my_decorator(func):
    """A simple decorator"""
    def wrapper():
        print("Before function call")
        func()
        print("After function call")
    return wrapper
@my_decorator
def say_hello():
    print("Hello!")
say_hello()