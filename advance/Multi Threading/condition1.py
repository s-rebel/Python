from threading import *
import time
import random
items=[]
c=Condition()
def consumer(c):
	while True:
		c.acquire()
		print('consumer waiting for updation')#Line 1
		c.wait()#goes in waiting state
		print('consumer gets notification and consume items:',items.pop())#Line 4
		c.release()
		time.sleep(5)

def producer(c):
	while True:
		c.acquire()
		item=random.randint(1,100)
		print('producer creates the items:',item)#Line 2
		items.append(item)
		print('producer giving notification to consumer:')#Line 3
		c.notify()
		c.release()
		time.sleep(5)

t1=Thread(target=consumer,args=(c,))
t2=Thread(target=producer,args=(c,))
t1.start()
t2.start()