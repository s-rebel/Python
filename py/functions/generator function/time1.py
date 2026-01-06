from random import *
import time
names=['astra','rebel','sunny','chinny']
subjects=['python','java','c','c++']
def people_list(num):
	result=[]
	for i in range(num):
		person={
					'id':i,
					'names':choice(names),
					'subj':choice(subjects)		
					 }
		result.append(person)
	return result
def people_generator(num):
	
	for i in range(num):
		person={
					'id':i,
					'names':choice(names),
					'subj':choice(subjects)		
					 }
		yield person
t1=time.perf_counter()
people=people_generator(1000000)
t2=time.perf_counter()
print('Time Taken:',t2-t1)