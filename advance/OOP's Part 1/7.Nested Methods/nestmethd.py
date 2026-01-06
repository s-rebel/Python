class Test:
	def m1(self):
		def calc(x,y):
			print('The Sum:',x+y)
			print('The Sub:',x-y)
			print('The Product:',x*y)
			print('The Div:',x/y)
			print('The Floor:',x//y)
			print()
		calc(10,20)
		calc(100,200)
t=Test()
t.m1()




