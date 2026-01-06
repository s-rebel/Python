from threading import *
import time
l=RLock()
print('Main Thread is trying to acquire lock')
l.acquire()
print('Main Thread is trying to acquire lock again')
l.acquire()
print('Main Thread is acquire lock')

