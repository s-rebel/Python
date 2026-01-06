class Test:
    def __init__(self):
        print("constructor execution...")
        print(id(self))

t=Test()
t.__init__()#calling explicitly
#only one object is created
