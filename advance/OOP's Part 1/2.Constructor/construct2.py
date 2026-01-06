class Test:
    def __init__(self,x):#x is an argument
        print("constructor execution...")
        print(id(self))

t=Test(2)
t.__init__(55)
