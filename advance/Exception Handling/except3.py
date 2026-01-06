#Flow of python is always from top to bottom.
#In python no requirement of child to parent or parent to child class.
try:
	x=int(input('Enter the 1st value:'))
	y=int(input('Enter the 2nd value:'))
	print(x/y)
except ArithmeticError:
	print('ArithmeticError')
except ZeroDivisionError:
	print('ZeroDivisionError')
