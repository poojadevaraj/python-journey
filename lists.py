#List items are ordered, changeable, and allow duplicate values.
numbers = [3,2,5,7,10]
max = numbers[0]
for number in numbers:
    if number > max:
        max = number
print(max)
