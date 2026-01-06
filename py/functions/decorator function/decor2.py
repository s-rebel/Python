def smart_division(func):
    def inner(x,y):
        if y==0:
            print('We get ZeroDivisional Error')
            return
        else:
            return func(x,y)
    return inner


def division(x,y):
    print("The division is:",x/y)
decorfunction=smart_division(division)


division(10,20)
decorfunction(10,20)

decorfunction(10,0)
division(100,20)
decorfunction(100,20)
division(10,3)
decorfunction(10,3)
