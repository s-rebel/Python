from threading import *
import time
def job():
	for x in range(10):
		print('Child Thread')
		time.sleep(2)
t=Thread(target=job)
t.start()
time.sleep(7)
print('End of Main Thread')
'''Output:
Child Thread
Child Thread
Child Thread
Child Thread
End of Main Thread
Child Thread
Child Thread
Child Thread
Child Thread
Child Thread
Child Thread'''