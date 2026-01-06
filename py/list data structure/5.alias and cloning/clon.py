l1=[10,20,30,40,50]
l2=l1[:]

print(id(l1))
print(id(l2))
l2[3]=707
print(l2)
print(l1)

#In cloning(by slice operator) duplicate list object created. 
