from threading import *
import time
l=Lock()
def wish(name):
	l.acquire()
	try:
		for x in range(10):
			print('Good Evening:',flush=True,end='')
			time.sleep(3)
			print(name)
	finally:
		l.release()
t1=Thread(target=wish,args=('Ronaldo',))
t2=Thread(target=wish,args=('Messi',))
t3=Thread(target=wish,args=('Zidane',))
t1.start()
t2.start()
t3.start()
