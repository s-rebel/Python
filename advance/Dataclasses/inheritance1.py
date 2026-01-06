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

b=B('astra',11,'Tesla',10000)
print(b)

#Output as the order from top to bottom i.e. super class to sub class

