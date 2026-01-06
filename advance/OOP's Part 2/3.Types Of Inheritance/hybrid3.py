class A:
	def m1(self):
		print('A Class Method')
class B:
	def m1(self):
		print('B Class Method')
class C:
	def m1(self):
		print('C Class Method')
class X(A,B):
	def m1(self):
		print('X Class Method')
class Y(B,C):
	def m1(self):
		print('Y Class Method')
class P(X,Y,C):
	def m1(self):
		print('P Class Method')
p=P()
p.m1()