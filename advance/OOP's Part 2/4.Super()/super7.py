#In child class static method we are not allowed to use super() generally.
#(But we can use in special way)
class P:
	a=10
	def __init__(self):
		self.b=20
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
		#print(super().a)
		#print(self.b)
		#super().m1()
		#super().m2()
		super().m3()
C.m4()
#Runtime Error