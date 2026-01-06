import csv 
f=open("abc.csv","r")
r=csv.reader(f)
data=list(r)
print(data)
for x in data:
	for y in x:
		print(y,"\t",end="")
	print()