l=["Shahrukh","Salmaan","Amir","Akshay","Jacky","Tiger"]
l1=[x[0] for x in l]
print(l1)
l2=[x.upper() for x in l if len(x)%2 == 0]
print(l2)
