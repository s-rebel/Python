from threading import *
import time
def display():
	for x in range(10):
		print('Sita Thread')
		time.sleep(2)
t=Thread(target=display)
t.start()
t.join()
for y in range(10):
	print('Rama Thread')