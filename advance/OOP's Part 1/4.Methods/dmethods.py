class Test:
	'''Determine the method based on calling'''
	def m1(cls):#cls or any name can be used
		print('Some Method Instance | Class | Static')
		print(id(cls))

Test.m1(10)#By Static method
#t=Test()
#t.m1()#By Instance method
#print(id(t))