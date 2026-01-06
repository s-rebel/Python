class Human:
	def __init__(self):
		self.name='Rebel'
		self.head=self.Head()#object creation
		self.brain=self.Brain()#object creation
	
	def display(self):
		print('Hello',self.name)
		self.head.talk()#calling direct
		self.brain.think()#calling direct
	
	class Head:
		def talk(self):
			print('Talking......')

	class Brain:
		def think(self):
			print('Thinking......')
h=Human()
h.display()
#h.head.talk()
#h.brain.think()