for item in 'Python':
    print(item)

for datas in range(5, 10, 2):
    print(datas)

#nested loop

for x in range(4):
    for y in range(3):
        print(f'({x}),({y})')


numbers = [5, 2, 5, 2, 2]
for x_count in numbers:
    output = ''
    for count in range(x_count):
        output += 'X'
    print(output)
