'''With frozen=False'''
from dataclasses import dataclass
@dataclass()
class Employee:
	ename:str
	eno:int
	esal:float
	eaddr:str
e1=Employee('Astra',17,10000,'Beed')
e1.esal=50000
print(e1)
#output:Employee(ename='Astra', eno=17, esal=50000, eaddr='Beed')