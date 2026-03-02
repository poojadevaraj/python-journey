year = input('Enter year: ')
print(type(year))
age = 2025 - int(year)
print(type(age))
print(age)

weight_lbs = input('Weight (lbs): ')
weight_kg = int(weight_lbs) * 0.45
print(weight_kg)

num = 42
num_str = str(num)
print("The answer is " + num_str)

num = 42
print(f"The answer is {num}")

num = 42
print("The answer is", num)