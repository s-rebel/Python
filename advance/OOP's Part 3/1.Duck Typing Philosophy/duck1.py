class Duck:
	def talk(self):
		print('Quack....Quack.....')
class Dog:
	def bark(self):
		print('Bow...Bow...')
def f1(obj):
	obj.talk()
d=Duck()
f1(d)
#d1=Dog()
#f1(d1)==>AttributeError: 'Dog' object has no attribute 'talk'