#positional arguments
def greet_user(first_name,last_name):
    print(f"Hi,I'm {first_name} {last_name}!")
    print("Welcome")

print("Start")
greet_user("John","Mary")
print("Finish")

#keyword arguments
def greet_user(first_name,last_name):
    print(f"Hi,I'm {first_name} {last_name}!")
    print("Welcome")

print("Start")
greet_user(last_name="John",first_name="Mary")
print("Finish")