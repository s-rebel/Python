class P:
	a=11
	def __init__(self):
		self.b=22
	def m1(self):
		print('Parent Instance Method')
	@classmethod
	def m2(cls):
		print('Parent Class Method')
	@staticmethod
	def m3():
		print('Parent Static Method')
class C(P):
	@staticmethod
	def m4():
		print(C.a)
		C.__init__(C)
		print(C.b)
		C.m1(C)
		C.m2()
		C.m3()
c=C()
c.m4()