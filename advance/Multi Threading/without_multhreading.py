import time
def squares(numbers):
	for n in numbers:
		time.sleep(1)
		print('Squares:',n*n)
def doubles(numbers):
	for n in numbers:
		time.sleep(1)
		print('Doubles:',2*n)
numbers=[1,2,3,4,5]
begintime=time.time()
squares(numbers)
doubles(numbers)
endtime=time.time()
print('The total time taken:',endtime-begintime)
#The total time taken: 10.113093137741089