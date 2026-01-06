class Test:
	def m1(self):
		print('No argument')
	def m1(self,a):
		print('Single argument')
	def m1(self,a,b):
		print('Two argument')
t=Test()
#t.m1()#TypeError
#t.m1(10)#TypeError
t.m1(10,20)