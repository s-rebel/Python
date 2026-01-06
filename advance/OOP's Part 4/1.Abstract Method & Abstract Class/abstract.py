from abc import *
class Test(ABC):
	@abstractmethod
	def m1(self):
		pass
t=Test()
#TypeError: Can't instantiate abstract class Test with abstract method m1