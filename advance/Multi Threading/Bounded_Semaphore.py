from threading import *
l=BoundedSemaphore(2)
l.acquire()
l.acquire()
l.release()
l.release()
l.release()
l.release()
print('End')