from threading import *
import time
import random
import queue
q=queue.Queue()
def producer(q):
	while True:
		item=random.randint(1,100)
		print('producer producing items:',item)
		q.put(item)
		print('producer giving notification to consumer about items')
		time.sleep(10)
def consumer(q):
	while True:
		print('consumer waiting for notification')
		print('consumer getting notification and consume items:',q.get())
		time.sleep(10)
t1=Thread(target=consumer,args=(q,))
t2=Thread(target=producer,args=(q,))
t1.start()
t2.start()

