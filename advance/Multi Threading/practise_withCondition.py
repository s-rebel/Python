from threading import *
import time
c=Condition()
def producer(c):
	with c:
		print('producer produces items')
		c.notify()
		print('producer gives notification')
def consumer(c):
	with c:
		print('consumer waiting for items')
		c.wait()
		print('consumer getting notification')
t1=Thread(target=consumer,args=(c,))
t2=Thread(target=producer,args=(c,))
t1.start()
t2.start()

