class Student:
	def __init__(self,name,rollno):
		self.name=name
		self.rollno=rollno
	def __str__(self):
		return f'Name:{self.name} and Rollno:{self.rollno}'
s1=Student('Astra',10)
s2=Student('Rebel',14)
print(s1)
print(s2)

