#for variables = text with lowercase,text seperated with underscores
#classes = fiest letter of text is caps
class Point:
    def move(self):
        print("move")
    def draw(self):
        print("draw")
point1 = Point()   #object
point1.draw()
point1.x = 10
print(point1.x)