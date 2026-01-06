from dataclasses import dataclass
from dataclasses import asdict,astuple
@dataclass
class B:
	name: str
	id: int
	car: str

b=B('astra',11,'Tesla',)
print(b)
dictas=asdict(b)
print(dictas)
tupleas=astuple(b)
print(tupleas)
