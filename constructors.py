#constructor is a function that get called when the tym of creating an object
class Point:
    def __init__(self,x,y):   #initialize object,self is reference to current object
        self.x = x
        self.y = y
    def move(self):
        print("move")
    def draw(self):
        print("draw")
point1 = Point(10,20)  
print(point1.x)