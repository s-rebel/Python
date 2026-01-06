class Engine:
	a=10
	def __init__(self):
		self.b=20
	
	def m1(self):
		print('Engine Specific Functionality')
class Car:
	def __init__(self):
		self.engine=Engine()
	
	def m2(self):
		print('class Car using Engine class functionality')
		print(self.engine.a)#Engine.a
		print(self.engine.b)#Engine.b
		self.engine.m1()#Engine.m1()
c=Car()
c.m2()
