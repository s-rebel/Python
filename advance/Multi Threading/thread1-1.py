from threading import *
def display():
	print('Child Thread Name:',current_thread().getName())
t=Thread(target=display)
t.start()
print('Main Thread Name:',current_thread().getName())
