try:
	x=int(input('Enter the 1st value:'))
	y=int(input('Enter the 2nd value:'))
	print(x/y)
except ZeroDivisionError:
	print('ZeroDivisionError')
except ValueError:
	print('ValueError')