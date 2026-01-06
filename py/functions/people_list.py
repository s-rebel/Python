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
print(people_list(4))