#From child class, class method we can't access parent instance methods & constructors by
#using super() directly(but indirectly possible).But we can access class as well as static method.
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
	@classmethod
	def m4(cls):
		#super().__init__()==>Invalid
		#super().m1()==>Invalid
		super().m2()
		super().m3()
#c=C()==>Indirect
#c.m1()==>Indirect
C.m4()