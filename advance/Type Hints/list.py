'''This code is developed by Developer s_rebel'''
def getnames():
	names=[]
	names.append('Astra')
	names.append('Rebel')
	names.append('Sunny')
	names.append(10.25)
	return names

#This code by user who don't know the elements of list
name=getnames()
for x in name:
	print(f'The name {x} contains {len(x)} characters')

#Output:TypeError: object of type 'float' has no len()