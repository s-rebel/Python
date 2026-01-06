class Test:
    def __init__(self):
        self.a=10
        self.b=20
        self.c=30
        self.d=40
t1=Test()
del t1.c
t2=Test()
del t2.a
print(t1.__dict__)
print(t2.__dict__)
#Delete the Instance Variables outside of the class
