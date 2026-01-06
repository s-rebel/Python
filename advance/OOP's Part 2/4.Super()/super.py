class Person:
	def __init__(self,name,age):
		self.name=name
		self.age=age
	def m1(self):
		print('Name',self.name)
		print('Age',self.age)

class Student(Person):
	def __init__(self,name,age,rollno,marks):
		super().__init__(name,age)
		self.rollno=rollno
		self.marks=marks
	def m2(self):
		super().m1()
		print('Rollno',self.rollno)
		print('Marks',self.marks)

s=Student('Astra',27,11,90)
s.m2()