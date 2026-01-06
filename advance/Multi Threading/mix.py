from threading import *
import time
def job():
	for x in range(10):
		print('Child Thread')
		time.sleep(2)
t=Thread(target=job)
t.setDaemon(True)
t.start()
t.join(5)
for x in range(10):
	print('Main Thread')