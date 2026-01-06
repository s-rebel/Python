#How to call Method of a particular super class
class A:
	def m1(self):
		print('A Class Method')
class B(A):
	def m1(self):
		print('B Class Method')
class C(B):
	def m1(self):
		print('C Class Method')
class D(C):
	def m1(self):
		print('D Class Method')
class E(D):
	def m1(self):
		super(B,self).m1()#By using super class of that class
		#A.m1(self)#By using directly class name
e=E()
e.m1()