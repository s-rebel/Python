#From child class method how to call Parent Constructors and Parent Instance Methods
class P:
	def __init__(self):
		print('Parent Constructor')
	
	def m1(self):
		print('Parent Instance Method')
class C(P):
	@classmethod
	def m2(cls):
		super(C,cls).__init__(cls)
		super(C,cls).m1(cls)
C.m2()