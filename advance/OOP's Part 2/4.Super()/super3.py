#Case-1:From child class we are not allowed to access parent instance variables by using
#super(),compulsory we should use self only & for static variables we use super()
class P:
	a=10
	def __init__(self):
		self.b=20
class C(P):
	def m1(self):
		super().__init__()
		print(super().a)
		print(self.b)
c=C()
c.m1()