from threading import *
import time
def job(name):
	for x in range(10):
		print('Good Night:',end='')
		time.sleep(5)
		print(name)
		
t1=Thread(target=job,args=('Ronaldo',))
t2=Thread(target=job,args=('Messi',))
t1.start()
t2.start()
'''Output:
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Ronaldo
Messi
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Ronaldo
Messi
Good Night:Good Night:Ronaldo
Messi
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Messi
Ronaldo
Good Night:Good Night:Messi
Ronaldo'''