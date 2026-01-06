def decor(func):
    def inner(name):
        if name=='ravi':
            print("Hey ravi how is going??")
        else:
            func(name)
    return inner

@decor
def wish(name):
    print('heloo',name,'how r u??')

wish('sunny')
wish('ravi')
wish('hunny')
