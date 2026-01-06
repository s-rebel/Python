from threading import *
import time
e=Event()
def producer():
	time.sleep(5)
	print('producer makes items')
	e.set()
	print('producer gives notification to consumer')
def consumer():
	print('consumer waiting for notification')
	e.wait(10)
	print('consumer get notification')
t1=Thread(target=producer)
t2=Thread(target=consumer)
t1.start()
t2.start()
