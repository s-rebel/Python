def outer():
    def inner(x,y):
        print("The sum",x+y)
        print("The average",(x+y)/2)
        print()
    inner(10,20)
    inner(100,200)
    inner(20,30)
    inner(50,20)
outer()
