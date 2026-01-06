class Test:
    def __init__(self):
        self.a=10
        self.b=20
        self.c=30
        self.d=40

    def info(self):
        self.a=111
        self.c=777

t=Test()
t.info()
print(t.__dict__)
