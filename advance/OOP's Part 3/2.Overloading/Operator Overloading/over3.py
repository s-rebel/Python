class Book:
	def __init__(self,pages):
		self.pages=pages
	def __add__(self,other):
		print('add method calling')
		total=self.pages+other.pages
		return Book(total)
	def __str__(self):
		print('str method calling')
		#return self.pages ==> TypeError: __str__ returned non-string (type int)
		return str(self.pages)
b1=Book(111)
b2=Book(222)
b3=Book(333)
b4=Book(444)
print(b1+b2+b3+b4)

