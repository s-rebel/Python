try:
	print('try')
	print(100/0)
except ZeroDivisionError:
	print('except')
finally:
	print('finally')