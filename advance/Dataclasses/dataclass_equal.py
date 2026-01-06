from dataclasses import dataclass
@dataclass
class Employee:
	ename:str
	eno:int
	esal:float
	eaddr:str

e1=Employee('Astra',17,10000,'Beed')
e2=Employee('Rebel',4,20000,'Hyd')
e3=Employee('Astra',17,10000,'Beed')
print(e1)
print(e2)
print(e1==e2)
print(e1==e3)
