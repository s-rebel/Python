print('Statement-1')
try:
	print(10/0)
except ZeroDivisionError as x:
	print(10/2)
	print(x)
print('Statement-3')
