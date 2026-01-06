#Occurence without count method by using Dictionary.
s=input("Enter some string:")
d={}

for x in s:
    d[x]=d.get(x,0)+1
for k,v in sorted(d.items()):
    print("{} is occurs at {} times".format(k,v))
