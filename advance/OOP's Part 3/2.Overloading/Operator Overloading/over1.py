class Student:
	def __init__(self,name,marks):
		self.name=name
		self.marks=marks
	def __gt__(self,other):
		return self.marks>other.marks
	def __ge__(self,other):
		return self.marks>=other.marks
	def __lt__(self,other):
		return self.marks<other.marks
	def __le__(self,other):
		return self.marks<=other.marks
	
s1=Student('Astra',98)
s2=Student('Rebel',98.01)
print(s1>s2)
print(s1>=s2)
print(s1<s2)
print(s1<=s2)
