class Test:
    a=100
    def __init__(self):
        self.b=200

    @classmethod
    def m1(cls):
        cls.a=300
        cls.b=400

t1=Test()
t2=Test()
t1.m1()
print(t1.a,t1.b)
print(t2.a,t2.b)
print(Test.a,Test.b)
