from dataclasses import dataclass,field

@dataclass
class Student:
	name: str
	id: int
	rollno: int=field(init=False)
	marks: float

	def __post_init__(self):
		self.rollno=888
s1=Student('Astra',177,77)
print(s1)