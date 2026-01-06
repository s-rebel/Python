from dataclasses import dataclass
@dataclass
class Car:
	name:str
	model:str
	color:str

@dataclass
class Person(Car):
	pname:str

p=Person('Tata','SUV','Black','Astra')
print(p)