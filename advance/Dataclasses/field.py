from dataclasses import dataclass,field
@dataclass()
class Student:
	name:str=field(repr=False)
	rollno:int=field
	marks:int=field
s1=Student('Astra',17,80)
s2=Student('Rebel',7,88)
s3=Student('Astra',17,80)
s2.marks=90
print(s1.name,s1.rollno,s1.marks)
print(s1)
print(s2)
print(s1==s2)
print(s1==s3)
