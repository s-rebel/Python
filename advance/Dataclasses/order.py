'''With order=False'''
from dataclasses import dataclass
@dataclass()
class Employee:
	ename:str
	eno:int
	esal:float
	eaddr:str
e1=Employee('Astra',17,10000,'Beed')
e2=Employee('Rebel',17,20000,'Ahmadabad')

e1.esal=50000
print(e1<e2)
#output:TypeError: '<' not supported between instances of 'Employee' and 'Employee'