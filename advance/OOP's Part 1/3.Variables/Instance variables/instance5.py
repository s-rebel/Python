class Test:
    def __init__(self):
        self.a=10
        self.b=20
        self.c=30
        self.d=40

    def info(self):
        del self.b
        del self.d

t=Test()
t.info()
print(t.__dict__)
#Delete the Instance Variables within the class
