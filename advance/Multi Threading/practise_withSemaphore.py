from threading import *
import time
s=Semaphore(2)
def wish(name):
	with s:
		for x in range(10):
			print('Good Evening:',flush=True,end='')
			time.sleep(3)
			print(name)

t1=Thread(target=wish,args=('Ronaldo',))
t2=Thread(target=wish,args=('Messi',))
t3=Thread(target=wish,args=('Bekham',))
t4=Thread(target=wish,args=('Rooney',))
t1.start()
t2.start()
t3.start()
t4.start()


