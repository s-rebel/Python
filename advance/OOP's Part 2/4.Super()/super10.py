#Mixing of calling from Child class,class method and static method to parent Construct,Instance,Class and Static Methods.
class A:
	a=10
	def __init__(self):
		print('Parent Constructors')
	def m(self):
		print('Parent Instance Method')
	@classmethod
	def m1(cls):
		print('Parent Class Method')
	@staticmethod
	def m2():
		print('Parent Static Method')
class B(A):
	@classmethod
	def m3(cls):
		print(super().a)
		super(B,cls).__init__(cls)
		super(B,cls).m(cls)
		super(B,B).m1()
		super(B,B).m2()
B.m3()