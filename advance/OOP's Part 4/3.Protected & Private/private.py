#For accessing the private variables indirectly.
class Test:
	__x=10
	def __init__(self):
		self.__y=20
t=Test()
print(Test._Test__x) # or print(t._Test__x)
print(t._Test__y)
