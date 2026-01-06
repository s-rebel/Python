class P1:
	def m1(self):
		print('P1 Method')
class P2:
	def m1(self):
		print('P2 Method')
class C(P2,P1):#Based on order it will gives output
	def m3(self):
		print('Child Class Method')
c=C()
c.m1()
c.m3()