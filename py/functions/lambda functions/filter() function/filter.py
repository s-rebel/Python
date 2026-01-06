def iseven(n):
    if n%2==0:
        return True
    else:
        return False
l1=[0,5,10,15,20,25,30,35,40]
l=list(filter(iseven,l1))
print(l)
# Without lambda function
