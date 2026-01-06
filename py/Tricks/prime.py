for x in range(11):
	if x==0:
		pass
	elif x==1:
		pass
	else:
		for y in range(2,x):
			if x%y==0:
				break
		else:
			print('Prime Numbers:',x)