from abc import *
class P(ABC):
	@abstractmethod
	def m1(self):pass
	@abstractmethod
	def m2(self):pass
class C(P):
	def m1(self):
		print('m1 implementation')
c=C()
c.m1()
#TypeError: Can't instantiate abstract class C with abstract method m2
