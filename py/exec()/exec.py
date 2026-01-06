l=list(range(21))
print(l)
exec("a=sum(x**2 for x in l if x%2==0)")
print(a)