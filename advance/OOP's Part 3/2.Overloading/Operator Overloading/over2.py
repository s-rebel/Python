class Employee:
	def __init__(self,name,salary):
		self.name=name
		self.salary=salary
	def __mul__(self,other):
		return self.salary*other.days

class Timesheet:
	def __init__(self,name,days):
		self.name=name
		self.days=days
	def __mul__(self,other):
		return self.days*other.salary

e=Employee('Astra',10000)
t=Timesheet('Astra',30)
print('This month salary is:',e*t)
print('This month salary is:',t*e)
