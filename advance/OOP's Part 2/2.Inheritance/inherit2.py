class P:
	def __init__(self):
		print('This is from Parent class')
class C(P):
	def __init__(self):
		super().__init__()
		print('This is from Child class')

c=C()
