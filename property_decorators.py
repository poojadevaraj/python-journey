class Student:
    def __init__(self,mark,name):
        self.mark = mark
        self.name = name
        #getter
    def mark(self,mark):
        return self.mark
        #setter
    def mark(self,value):
        if value < 0 or value > 100:
            print("Invalid mark")
        else:
            return self.mark
    def name(self):
        return self._name
    #name.deleter
    def name(self):
        del self._name
s1 = Student(90,"abc")
print(s1.mark)
s1.mark = 95
print(s1.mark)
print(s1.name)
del s1.name      # deletes _name
        