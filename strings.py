course = "Python's course for beginners"
print(course)
print(course[-2])
print(course[0:3])
print(course[1:])
print(course[:]) #copy a string
print(course[1:-1])
course1 = 'Python course for "Beginners"'
print(course1)
print(course1.upper())
print(course1.find('P'))
print(course1.replace('Beginners', 'Absolute Beginners'))
print(course1.title())
print('python' in course1)
double_line = '''
Hi
THis is sample code
'''
print(double_line)

first = 'abc'
last = 'xyz'
msg = f'{first} [{last}] is a coder'
print(msg)