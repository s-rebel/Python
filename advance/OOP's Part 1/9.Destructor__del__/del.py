import time
class Test:
	def __init__(self):
		print('Object creation initiation......')
	
	def __del__(self):
		print('Performing Cleanup activities.....')

t=Test()
print('Using "t" based on our requirement')
print()
time.sleep(5)
t=None
print('Work with "t" is completed now eligible for GC')
print()
time.sleep(10)
print('Thanks for using application')