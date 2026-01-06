import time
class Test:
	def __init__(self):
		print('Object creation initiation......')
	
	def __del__(self):
		print('Performing Cleanup activities.....')

t1=Test()
t2=t1
t3=t2
del t1
time.sleep(5)
print('Object not yet destroyed after deleting t1')
del t2
time.sleep(5)
print('Object not yet destroyed after deleting t2')
del t3
time.sleep(5)
print('This time object get destroyed after deleting t3')
print('Thanks for using this app')