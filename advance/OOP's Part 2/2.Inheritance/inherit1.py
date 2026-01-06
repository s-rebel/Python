class P:
	def m1(self):
		print('This is from Parent class')
class C(P):
	def m2(self):
		print('This is from Child class')
c=C()
c.m1()
c.m2()