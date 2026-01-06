from abc import *
class CollegeAutomation(ABC):
	@abstractmethod
	def m1(self):pass
	@abstractmethod
	def m2(self):pass
	@abstractmethod
	def m3(self):pass
class AbstractClass(CollegeAutomation):
	def m1(self):
		print('m1 implementing')
class ConcreteClass(AbstractClass):
	def m2(self):
		print('m2 implementing')
	def m3(self):
		print('m3 implementing')
c=ConcreteClass()
c.m1()
c.m2()
c.m3()