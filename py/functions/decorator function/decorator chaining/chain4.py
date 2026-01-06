def decor1(func):
	def inner1():
		print('decor1 enhanced function')
		#func()
	return inner1
def decor2(func):
	def inner2():
		print('decor2 enhanced function')
		func()
	return inner2
@decor2
@decor1
def f1():
	print('Original function')
f1()