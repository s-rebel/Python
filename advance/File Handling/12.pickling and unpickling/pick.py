import emp1,pickle
f=open('emp1.dat','wb')
n=int(input('Enter the Number Employee:'))
for x in range(n):
	eno=int(input('Enter the Employee Number:'))
	ename=input('Enter the Employee Name:')
	esal=float(input('Enter the Employee Salary:'))
	eaddr=input('Enter the Employee Address:')
	e=emp1.Employee(eno,ename,esal,eaddr)
	pickle.dump(e,f)
print('pickling done successfully')
