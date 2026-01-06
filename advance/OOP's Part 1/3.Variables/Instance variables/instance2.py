class Test:
    def __init__(self):
        self.a=10
        self.b=20

    def info(self):
        print(self.a)
        print(self.b)#inside of a class by self V

t=Test()
t.info()
print(t.a,t.b)#outside of a class by Object reference V

#How to access Instance V inside and outside of a class
