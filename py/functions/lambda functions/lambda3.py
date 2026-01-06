big = lambda a,b:a if a>b else b
a=int(input("Enter the 1st number:"))
b=int(input("Enter the 2nd number:"))
print("The biggest number between {} and {} is:{}".format(a,b,big(a,b)))
