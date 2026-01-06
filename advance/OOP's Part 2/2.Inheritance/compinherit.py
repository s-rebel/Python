class Car:
	def __init__(self,cname,model,color):
		self.cname=cname
		self.model=model
		self.color=color
	def car_info(self):
		print('Car Name:',self.cname)
		print('Car Model:',self.model)
		print('Car Color:',self.color)
class Person:
	def __init__(self,name,age):
		self.name=name
		self.age=age
	def eat_n_drink(self):
		print('Eat Biryani and Drink Beer')
class Employee(Person):
	def __init__(self,name,age,no,car):
		super().__init__(self,name)
		self.no=no
		self.car=car
	def work(self):
		print('Python coding....')
	def emp_info(self):
		print('Employee Name:',self.name)
		print('Employee Age:',self.age)
		print('Employee No:',self.no)
		print('Employee Car info:')
		self.car.car_info()
c=Car('Mercedes','Benz','Black')
e=Employee('Rebel',26,17,c)
e.eat_n_drink()
e.work()
e.emp_info()




