from threading import *
class MyThread(Thread):
	def run(self):#Predefined Method inside Thread class
		for x in range(10):
			print('Child Thread')
t=MyThread()
t.start()
for x in range(10):
	print('Main Thread')