from dataclasses import dataclass

class A:
	def __init__(self):
		self.x=11

@dataclass
class B(A):
	x: int
	def __pre_init__(self):
		super().__init__()
b=B(x=111)
print(b.x)

#Output=111


