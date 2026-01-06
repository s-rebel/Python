from abc import *
class P(ABC):
	@abstractmethod
	def m1(self):pass
	def m2(self):
		print('m2 implementation')
class C(P):
	def m1(self):
		print('m1 implementation')
c=C()
c.m1()
c.m2()
