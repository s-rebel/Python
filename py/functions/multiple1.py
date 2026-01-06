def cal(x,y):
    sum=x+y
    sub=x-y
    mult=x*y
    div=x/y
    return sum,sub,mult,div
t=cal(10,20)
print("The results are:")
for i in t:
    print(i)
