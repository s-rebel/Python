l=[0,1,2,3,4,5,6,7,8,9]
x=len(l)

for i in range(x):
    print("{} is available at pos ind:{} and neg ind:{}".format(l[i],i,i-x))
