class Outer:
	def __init__(self):
		print('Outer class object creation.....')
	class Inner():
		def __init__(self):
			print('Inner class object creation.....')
		class Deeper:
			def __init__(self):
				print('Deeper class object creation.....')
			def m1(self):
				print('Inner class method')
#Outer().Inner().Deeper().m1()
o=Outer()
i=o.Inner()
d=i.Deeper()
d.m1()