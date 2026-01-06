class P:
	def __init__(self):
		print('Parent Class Constructor')
class C(P):
	def __init__(self):
		super().__init__()
		print('Child Class Constructor')
c=C()