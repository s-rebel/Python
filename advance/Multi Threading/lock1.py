from threading import *
l=Lock()
print('Thread aquired')
#l.acquire()
print('Thread released')
l.release()
'''Output:RuntimeError: release unlocked lock'''
