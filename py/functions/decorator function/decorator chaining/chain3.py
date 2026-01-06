def decor1(func):
    def inner():
        x=func()
        return x*x
    return inner

def decor2(func):
    def inner():
        x=func()
        return 2*x
    return inner

def decor3(func):
    def inner():
        x=func()
        return 3*x
    return inner

@decor3
@decor2
@decor1 

def wish():
    return 10

print(wish())

#for order @decor2
#          @decor1 #200 

#for order @decor1
#          @decor2 #400
