f=open('astra.txt','r')
list=f.readlines()
for x in list:
	print(x,end='')
f.close()

