class P:
	def m1(self):
		print('Parent Method')
class C1(P):
	def m2(self):
		print('Child Method')
class C2(P):
	def m3(self):
		print('Sub child Method')
c=C1()
c.m1()
c.m2()
#c=C2()
#c.m1()
#c.m3()
