import os
try:
	print('try')
	os._exit(0)#Successful exit(0).
except ZeroDivisionError:
	print('except')
finally:
	print('finally')