for x in range(31):
	if x%3==0:
		print('Hi',x)
	elif x%5==0:
		print('Bye',x)
	elif (x%3==0) and  (x%5==0):
		print('Hi-Bye',x)
else:
	print('Code End.....')