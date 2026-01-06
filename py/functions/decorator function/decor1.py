def decor(func):
    def inner(name):
        if name=='ravi':
            print("Hey ravi how is going??")
        else:
            func(name)
    return inner

def wish(name):
    print('heloo',name,'how r u??')

decorfunction=decor(wish)

wish('sunny')
decorfunction('sunny')

wish('ravi')
decorfunction('ravi')

