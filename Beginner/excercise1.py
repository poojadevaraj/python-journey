numbers = [2,4,5,2,9,7,8]
output = []
for number in numbers:
    if number not in output:
        output.append(number)
print(output)