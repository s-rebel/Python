class P:
	a=10
	def __init__(self):
		self.b=20
	def m1(self):
		print('Instance Method')
	@classmethod
	def m2(self):
		print('Class Method')
	@staticmethod
	def m3():
		print('Static Method')
class C(P):
	a=777
	def __init__(self):
		self.b=888
		super().__init__()
		print(super().a)#for static variable
		print(self.b)#for Instance variable
		super().m1()
		super().m2()
		super().m3()
c=C()
