phone = input("Phone: ")
output = ""
print(phone)
numbers = {
    "1" : "One",
    "2" : "Two",
    "3" : "Three",
}
for digit in phone:
    output += numbers.get(digit, "!") + " "
print(output)
# print(numbers["1,2,3"])