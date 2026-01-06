def decor1(func):
    def inner(name):
        print("hey buddy")
        func(name)
    return inner

def decor2(func):
    def inner(name):
        print("hey man")
        func(name)
    return inner

@decor2
@decor1
def wish(name):
    print(name,'heloo')

wish("durga")
