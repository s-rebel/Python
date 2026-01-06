class Car:
	def __init__(self):
		self.name='Tesla'
		self.model='Suv'
		self.color='Black'
	def m1(self):
		print('Car Name:',self.name)
		print('Car Model:',self.model)
		print('Car Color:',self.color)
class Employee:
	def __init__(self,ename,eno):
		self.ename=ename
		self.eno=eno
		self.car=Car()
	def m2(self):
		print('Employee Name:',self.ename)
		print('Employee No:',self.eno)
		print('Employee Car Info>>>>')
		self.car.m1()

e=Employee('Rebel',17)
e.m2()