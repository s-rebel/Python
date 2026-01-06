class Employee:
	def __init__(self,ename,eno,esal,eaddr):
		self.ename=ename
		self.eno=eno
		self.esal=esal
		self.eaddr=eaddr
	def __repr__(self,other):
		return f'Name:{self.ename}\nNo:{self.eno}\nSalary:{self.esal}\nAddress:{self.addr}'
	def __eq__(self,other):
		return(self.ename,self.eno,self.esal,self.eaddr)==(other.ename,other.eno,other.esal,other.eaddr)

e1=Employee('Astra',17,10000,'Beed')
e2=Employee('Rebel',4,20000,'Hyd')
e3=Employee('Astra',17,10000,'Beed')
print(e1==e2)
print(e1==e3)
