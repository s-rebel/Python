from threading import *
def display():
	print('Child Thread:',current_thread().getName())
t=Thread(target=display,name='astra')
t.start()
print('Main Thread:',current_thread().getName())
print('Main Thread:',current_thread().name)
