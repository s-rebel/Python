class Car:
	def __init__(self,name,model,color):
		self.name=name
		self.model=model
		self.color=color
	
	def car_info(self):
		print('Car Name:',self.name)
		print('Car Model:',self.model)
		print('Car Color:',self.color)
class Employee:
	def __init__(self,ename,eno,ecar):
		self.ename=ename
		self.eno=eno
		self.ecar=ecar
	
	def emp_info(self):
		print('Employee Name:',self.ename)
		print('Employee Number:',self.eno)
		print('Employee Car Info>>>>')
		self.ecar.car_info()
c=Car('Mercedes','X211','Black')
e=Employee('Rebel',17,c)
e.emp_info()


