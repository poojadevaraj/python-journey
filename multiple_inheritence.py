class A:
    def __init__(self):
        print("Red color")
        super().__init__()

class B:
    def __init__(self):
        print("Blue color")
        super().__init__()

class C(A,B):
    def __init__(self):
        print("Green color")
        super().__init__()

obj = C()