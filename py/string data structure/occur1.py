#occurances 
s=input("Enter some string:")
s1=set(s)

for x in sorted(s1):
    print("{} is occurs {} times".format(x,s.count(x)))
