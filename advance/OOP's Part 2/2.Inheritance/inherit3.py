class Person:
	def __init__(self,name,age):
		self.name=name
		self.age=age
	def eat_n_drink(self):
		print('Eat Chicken65 and drink Beer')
class Employee(Person):
	def __init__(self,name,age,no,car):
		super().__init__(name,age)
		self.no=no
		self.car=car
	def work(self):
		print('Coding the pyhon.....')
	def emp_info(self):
		print('Employee Name:',self.name)
		print('Employee Age:',self.age)
		print('Employee No:',self.no)
		print('Employee Car:',self.car)
e=Employee('rebel',26,889922,'Benz')
e.eat_n_drink()
e.work()
e.emp_info()

