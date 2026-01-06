from dataclasses import dataclass

@dataclass
class A:
	name: str
	id: int
	car: str

@dataclass
class B(A):
	sal: float
	car: str

	def __init__(self,name,car,id,sal):
		self.name=name
		self.car=car
		self.id=id
		self.sal=sal

b=B('astra','Tesla',11,10000)
print(b)

#Output as the order from top to bottom i.e. super class to sub class not from __init__.

