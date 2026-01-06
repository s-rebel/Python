x=10
def f1():
    x=20
    print(x)
    print(globals()['x'])

f1()
