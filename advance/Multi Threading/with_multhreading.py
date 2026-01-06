from threading import *
import time
def squares(numbers):
	for n in numbers:
		time.sleep(1)
		print('Squares:',n*n)
def doubles(numbers):
	for n in numbers:
		time.sleep(1)
		print('Doubles:',2*n)
numbers=[1,2,3,4,5]
begintime=time.time()
t1=Thread(target=squares,args=(numbers,))
t2=Thread(target=doubles,args=(numbers,))
t1.start()
t2.start()
t1.join()
t2.join()
endtime=time.time()
print('The total time taken:',endtime-begintime)
#The total time taken: 5.0515313148498535