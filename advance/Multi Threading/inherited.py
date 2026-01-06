from threading import *
import time
def job1():
	print('job1 executed')
	print(current_thread().name,'is Daemon or not:',current_thread().daemon)
	t=Thread(target=job2,name='Child Thread-1') 
	#t.setDaemon(False)
	print('Child Thread-2 is Daemon or not:',t.daemon)
	t.start()

def job2():
	print('job2 executed but inherited by job1')

t=Thread(target=job1,name='Child Thread-1')
t.setDaemon(True)
t.start()
time.sleep(5)
print('End of Main Thread')