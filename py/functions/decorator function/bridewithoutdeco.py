def f1(func):
    def inner(name):
        print('go to beauty parlour')
        func(name)
    return inner

def f2(func):
    def inner(name):
        print('then go to shopping')
        func(name)
    return inner

def f3(func):
    def inner(name):
        print('go to jwellery shop')
        func(name)
    return inner

def wish(name):
    print(name,'Now u get complete')

d=f1(wish)
d1=f2(d)
d2=f3(d1)
d2('durga')
