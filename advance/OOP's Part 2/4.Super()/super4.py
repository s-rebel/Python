#Case-2:From child class constructor & instance method,we can access parent instance method,
#static method & class method bu sing super().
class P:
	def __init__(self):
		print('Parent Class Constructor')
	def m1(self):
		print('Parent Instance Method')
	@classmethod
	def m2(cls):
		print('Parent Class Method')
	@staticmethod
	def m3():
		print('Parent Static Method')
class C(P):
	def __init__(self):
		super().__init__()
		super().m1()
		super().m2()
		super().m3()
	def m1(self):
		super().__init__()
		super().m1()
		super().m2()
		super().m3()
c=C()
c.m1()