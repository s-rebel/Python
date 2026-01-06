try:
	x=int(input('Enter the first value:'))
	y=int(input('Enter the second value:'))
	print(x/y)
except (ZeroDivisionError) as msg:
	print('Please enter valid input and error is:',msg)
except:
	print('Please enter valid input')