class TooYoungException(Exception):
	def __init__(self,arg):
		self.arg=arg
class TooOldException(Exception):
	def __init__(self,arg):
		self.arg=arg
age=int(input('Enter your age:'))
if age>60:
	raise TooOldException('You are now age baar')
elif age<18:
	raise TooYoungException('You are now to young to marry')
else:
	print('Thanks for registration with us....')