class Person:
	def __init__(self,name,dd,mm,yyyy):
		self.name=name
		self.dob=self.Dob(dd,mm,yyyy)
	
	def display(self):
		print('Hello Name:',self.name)
		self.dob.display()

	class Dob:
		def __init__(self,dd,mm,yyyy):
			self.dd=dd
			self.mm=mm
			self.yyyy=yyyy

		def display(self):
			print(f'The DOB is {self.dd}/{self.mm}/{self.yyyy}')
p=Person('Rebel',31,7,1995)
p.display()