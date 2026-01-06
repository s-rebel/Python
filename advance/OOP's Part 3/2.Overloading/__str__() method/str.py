#Without __str__() method
class Student:
	def __init__(self,name,marks):
		self.name=name
		self.marks=marks
s1=Student('Astra',90)
s2=Student('Rebel',92)
print(s1)
print(s2)
#Output:
#<__main__.Student object at 0x00000235444D4880>
#<__main__.Student object at 0x00000235444DE910>