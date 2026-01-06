class Test:
    a=10
    def __init__(self):
        Test.b=20

    def m1(self):
        Test.c=30
        
    @classmethod
    def m2(cls):
        Test.d=40
        cls.e=50

    @staticmethod
    def m3():
        Test.f=60

t=Test()
t.m1()
Test.m2()
Test.m3()
Test.g=70
print(Test.__dict__)

#{'__module__': '__main__', 'a': 10, '__init__': <function Test.__init__ at 0x000002277F179430>, 'm1': <function Test.m1 at 0x000002277F1795E0>, 'm2': <classmethod object at 0x000002277F136700>, 'm3': <staticmethod object at 0x000002277F136E80>, '__dict__': <attribute '__dict__' of 'Test' objects>, '__weakref__': <attribute '__weakref__' of 'Test' objects>, '__doc__': None, 'b': 20, 'c': 30, 'd': 40, 'e': 50, 'f': 60, 'g': 70}        
