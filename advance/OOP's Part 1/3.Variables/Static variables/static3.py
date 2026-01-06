class Test:
    x=10
    def __init__(self):
        Test.x=20

    def m1(self):
        Test.x=30

    @classmethod
    def m2(cls):
        cls.x=40

    @staticmethod
    def m3():
        Test.x=50

t=Test()
t.m1()
t.m2()
t.m3()
t.x=200
print(Test.x)
