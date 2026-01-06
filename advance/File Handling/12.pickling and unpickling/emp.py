import pickle
class Employee:
	def __init__(self,eno,ename,esal,eaddr):
		self.eno=eno
		self.ename=ename
		self.esal=esal
		self.eaddr=eaddr
	def display(self):
		print(self.eno,'\t',self.ename,'\t',self.esal,'\t',self.eaddr)
with open('emp.dat','wb') as f:
	e=Employee('1717','Astra',100000,'Hyd')
	pickle.dump(e,f)
	print('pickling successfully done')
with open('emp.dat','rb') as f:
	obj=pickle.load(f)
	print('unpickling successfully done')
	obj.display()
