import time
class Test:
	def __init__(self):
		print('Object creation initiation......')
	
	def __del__(self):
		print('Performing Cleanup activities.....')

list=[Test(),Test(),Test()]#At the end automatically object destroyed 
time.sleep(5)
print('End of application')