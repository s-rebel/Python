from threading import *
l=Semaphore()
print('Main Thread trying to acquire semaphore')
l.acquire()
print('Main Thread trying to acquire semaphore again')
l.acquire()
print('Done')
