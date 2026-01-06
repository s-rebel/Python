from threading import *
l=Semaphore(2)
l.acquire()
l.acquire()
l.release()
l.release()
l.release()
l.release()
print('End')