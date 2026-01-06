from threading import *
import time
c=Condition()
def consumer(c):
	c.acquire()
	print('consumer waiting for updation')#Line 1
	c.wait()#goes in waiting state
	print('consumer gets notification and consume items')#Line 4
	c.release()
def producer(c):
	c.acquire()
	time.sleep(5)
	print('producer creates the items')#Line 2
	print('producer giving notification to consumer')#Line 3
	c.notify()
	c.release()
t1=Thread(target=consumer,args=(c,))
t2=Thread(target=producer,args=(c,))
t1.start()
t2.start()