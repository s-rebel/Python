from threading import *
def display():
	for x in range(10):
		print('Child Thread')
t=Thread(target=display)#creating thread object 
t.start()#starting of thread
for x in range(10):
	print('Main Thread')