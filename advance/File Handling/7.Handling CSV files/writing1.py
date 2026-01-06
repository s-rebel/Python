import csv
f=open('emp.csv','w',newline='')
w=csv.writer(f)
w.writerow(['Name','No','Addr'])
n=int(input('Enter the number of people:'))
for i in range(n):
	name=input('Enter the Name:')
	no=input('Enter the Number:')
	addr=input('Enter the Address:')
	w.writerow([name,no,addr])
f.close()
print('Data updated to csv file successfully')
