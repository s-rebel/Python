#With __str__() method
class Student:
	def __init__(self,name,marks):
		self.name=name
		self.marks=marks
	def __str__(self):
		return f'Name:{self.name} & Marks:{self.marks}'
s1=Student('Astra',89)
s2=Student('Rebel',76)
print(s1)
print(s2)
#Output:
#Name:Astra & Marks:89
#Name:Rebel & Marks:76