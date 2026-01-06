from threading import *
import time
e=Event()
def trafficpolice():
	while True:
		time.sleep(10)
		print('Giving GREEN signal')
		e.set()
		time.sleep(20)
		print('Giving RED signal')
		e.clear()
def driver():
	num=0
	while True:
		print('Drivers waiting for GREEN signal')
		e.wait()
		print('Its green signal....go go go')
		while e.isSet():
			num=num+1
			print('Vehicle no is:',num,'crossing the line')
			time.sleep(2)
		print('Now its RED stop')
		print()
t1=Thread(target=trafficpolice)
t2=Thread(target=driver)
t1.start()
t2.start()




