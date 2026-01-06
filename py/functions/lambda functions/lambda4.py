big = lambda a,b,c:a if a>b>c else b if b>c else c
a=int(input("Enter the 1st number:"))
b=int(input("Enter the 2nd number:"))
c=int(input("Enter the 3rd number:"))
print("The biggest number between {},{} and {} is:{}".format(a,b,c,big(a,b,c)))
