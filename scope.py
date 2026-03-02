x = "global"

def outer():
    x = "enclosed"
    
    def inner():
        x = "local"
        print(x)      # local
    
    inner()
    print(x)          # enclosed

outer()
print(x)              # global

