class Test:
    def __init__(self):
        self.x=100##Instance Variable inside Constructor by using self.

    def nxt(self):
        self.y=200#Instance Variable inside Instance Method by using self.

t=Test()
t.nxt()
t.z=300#Instance Variable outside of the class by using object reference variable(t).
print(t.__dict__)
