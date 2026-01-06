#How to call parent class static method and parent class method from child class static method by using super().
class A:
	@classmethod
	def m1(cls):
		print('Parent Class Method')
	@staticmethod
	def m2():
		print('Parent Static Method')
class B(A):
	@staticmethod
	def m3():
		super(B,B).m1()
		super(B,B).m2()
B.m3()