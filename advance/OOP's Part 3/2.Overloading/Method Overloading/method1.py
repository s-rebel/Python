class Test:
	def sum(self,a=None,b=None,c=None):
		if a!= None and b!= None and c!= None:
			print('The sum of 3 numbers:',a+b+c)
		elif a!= None and b!= None:
			print('The sum of 2 numbers:',a+b)
		elif a!= None:
			print('The sum:',a)
		else:
			print('Enter at least one number to sum')
t=Test()
t.sum()
t.sum(10)
t.sum(10,20)
t.sum(10,20,30)

