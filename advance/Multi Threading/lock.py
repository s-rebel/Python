from threading import *
import time
l=Lock()
def wish(name):
	l.acquire()
	for x in range(10):
		print('Good Morning:',end='')
		time.sleep(5)
		print(name)
	l.release()
t1=Thread(target=wish,args=('Ronaldo',))
t2=Thread(target=wish,args=('Messi',))
t1.start()
t2.start()
'''Output:
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Ronaldo
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi
Good Morning:Messi'''
