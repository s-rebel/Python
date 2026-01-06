def smart_division(func):
    def inner(x,y):
        if y==0:
            print('We get ZeroDivisional Error')
            return
        else:
            return func(x,y)
    return inner

@smart_division
def division(x,y):
    print("The division is:",x/y)

division(10,20)
division(50,0)
division(100,20)
division(10,3)

