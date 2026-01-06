class Book:
	def __init__(self,pages):
		self.pages=pages
	def __add__(self,other):
		print('Calling add method')
		total=self.pages+other.pages
		return Book(total)
	def __mul__(self,other):
		print('Calling mul method')
		total=self.pages*other.pages
		return Book(total)
	def __str__(self):
		print('Calling str method')
		return str(self.pages)

b1=Book(11)
b2=Book(22)
b3=Book(33)
b4=Book(44)
print(b1+b2+b3+b4)
print(b1*b2*b3*b4)

