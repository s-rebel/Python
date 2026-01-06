#Number of Occurences of characters:

s=input("Enter some characters:")
l=[]

for x in s:
    if x not in l:
        l.append(x)
print(l)

for x in sorted(l):
    print("{} is occured {} times".format(x,s.count(x)))
