class Test:
    x=100
    def __init__(self):
        self.y=200

t1=Test()
t1.y=777
Test.x=888
t2=Test()

print(t1.x,t1.y)#888 777
print(t2.x,t2.y)#888 200
