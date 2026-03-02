from pathlib import Path

#Absolute path
#Relative path

path = Path("ecommerce")
print(path.exists())

# path = Path("email")
# print(path.mkdir())   create directory
# print(path.rmdir())   remove directory
#glob - get all files from current directory
for file in path.glob('*.py'):
    print(file)

#file modes => read(r),write(w),append(a),read and write(r+),binary mode(rb,wb)

file = open('classes.py','r')
content = file.read()
print(content)
file.close()

file = open('classes.py','r')
lines = file.readlines()
for line in lines:
    print(line.strip())
file.close

