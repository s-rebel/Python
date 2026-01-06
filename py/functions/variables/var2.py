x=11
def f1():
    global x
    x=22
    print(x)
def f2():
    print(x)

f1()
f2()
