class Employee:
	def __init__(self,ename,eno,esal):
		self.name=ename
		self.no=eno
		self.sal=esal
	
	def display(self):
		print('Employee Name:',self.name)
		print('Employee Number:',self.no)	
		print('Employee Salary:',self.sal)
	
class Test:
	def modify(emp):#Static method bcz 'emp' not pointing to current object like 'self'.
		emp.sal=emp.sal+100000
		emp.display()

e=Employee('Rebel',17,200000)
Test.modify(e)#Static method by calling

