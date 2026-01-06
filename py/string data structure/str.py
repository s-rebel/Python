s=input("Enter some string:")
l=len(s)
i=0

for x in s:
    print("The character present at +ve index {} and -ve index {} is:{}".format(i,i-l,x))
    i+=1
    
