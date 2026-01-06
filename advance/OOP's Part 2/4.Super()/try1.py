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
	def m4(self):
		print(super().a)
		C.__init__(self)
		print(self.b)
		C.m1(self)
		C.m2()
		C.m3()
c=C()
c.m4()