class Book:
	def __init__(self,pages):
		self.pages=pages
	def __add__(self,other):
		total=self.pages+other.pages
		return Book(total)
b1=Book(100)
b2=Book(200)
b3=Book(300)
b=b1+b2
print(b)#<__main__.Book object at 0x000001FDB6C1AF40>
print(b.pages)#<__main__.Book object at 0x000001C0E530A190>
					  #300
bx=b1+b2+b3
print(bx)#<__main__.Book object at 0x000002A95802AE50>