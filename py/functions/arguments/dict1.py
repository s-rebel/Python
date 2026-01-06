def f1(**kwargs):
    for k,v in kwargs.items():
        print(k,'=',v)
    print()

f1(n1=10,n2=20,n3=30,n4=40)
f1(name="Ravi",gf1='Sunny',gf2='Malaika',gf3="Hunny",n1=10,n2=20)
