def fact(n):
    if n==0:
        result=1
    else:
        result=n*fact(n-1)
    return result

for x in range(1,11):
    print("The Factorial",x,fact(x))
