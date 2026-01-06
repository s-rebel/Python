import emp1,pickle
f=open('emp1.dat','rb')
print('Employee Details......')
while True:
	try:
		obj=pickle.load(f)
		obj.display()
	except EOFError:
		print('All Employee Data are shown')
		break
f.close()
