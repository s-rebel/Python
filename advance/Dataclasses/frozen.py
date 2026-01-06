'''With frozen=True'''
from dataclasses import dataclass
@dataclass(frozen=True)
class Employee:
	ename:str
	eno:int
	esal:float
	eaddr:str
e1=Employee('Astra',17,10000,'Beed')
e1.esal=50000
print(e1)
#output:dataclasses.FrozenInstanceError: cannot assign to field 'esal'