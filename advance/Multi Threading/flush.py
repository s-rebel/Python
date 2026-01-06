from threading import *
import time
def display(name):
	for x in range(10):
		print('Good Evening:',flush=True,end='')
		time.sleep(3)
		print(name)
t=Thread(target=display,args=('Astra',))
t.start()