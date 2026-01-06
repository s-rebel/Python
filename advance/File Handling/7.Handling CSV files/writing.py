import csv
with open('empl.csv','w',newline='') as f:
	w=csv.writer(f)#returns csv writer object pointing to f
	w.writerow(['ENO','ENAME','ESAL','EADDR'])
	n=int(input('Enter the Number of Employee:'))
	for x in range(n):
		eno=int(input('Enter the Employee Number:'))
		ename=input('Enter the Employee Name:')
		esal=input('Enter the Employee Salary:')
		eaddr=input('Enter the Employee Address:')
		w.writerow([eno,ename,esal,eaddr])
print('Totally employees data written to csv file successfully')