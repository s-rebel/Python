class Duck:
	def talk(self):
		print('Quack....Quack.....')
class Human:
	def talk(self):
		print('Hello hi')
class Dog:
	def bark(self):
		print('Bow...Bow...')
def f1(obj):
	if hasattr(obj,'talk'):
		obj.talk()
	elif hasattr(obj,'bark'):
		obj.bark()
d=Duck()
f1(d)
d1=Dog()
f1(d1)
h=Human()
f1(h)