from threading import *
import time
def display():
	print(current_thread().getName(),'Started......')
	time.sleep(3)
	print(current_thread().getName(),'Ended......')
t1=Thread(target=display,name='Child Thread 1')
t2=Thread(target=display,name='Child Thread 2')
t3=Thread(target=display,name='Child Thread 3')
t4=Thread(target=display,name='Child Thread 4')
t1.start()
t2.start()
t3.start()
t4.start()
l=enumerate()
for x in l:
	print('Thread Name:',x.name)
time.sleep(10)
print('After 10 seconds sleeping.....The Thread present')
l=enumerate()
for y in l:
	print('Thread Name:',y.name)
