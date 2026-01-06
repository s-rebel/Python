class Human:
	def __init__(self):
		self.name='Rebel'
		self.head=self.Head()#Object creation Head()
		self.brain=self.head.Brain()#Object creation Brain()
	
	def display(self):
		print('Hey',self.name)
		self.head.talk()#Calling
		self.brain.think()#Calling

	class Head:
		def talk(self):
			print('Talking.....')

		class Brain:
			def think(self):
				print('Thinking......')
h=Human()
h.display()