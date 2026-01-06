from threading import *
class Test:
	def display(self):
		for x in range(10):
			print('Child Thread-1')
obj=Test()
t=Thread(target=obj.display)
t.start()
for x in range(10):
	print('Main Thread-1')
