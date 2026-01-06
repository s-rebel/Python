l=[10,20,30,40,50]
x=int(input("Enter some list to find index:"))

if x in l:
    print("{} is available at index:{}".format(x,l.index(x)))
else:
    print("{} is out of index".format(x))

