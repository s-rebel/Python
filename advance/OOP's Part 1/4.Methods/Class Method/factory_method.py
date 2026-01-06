from datetime import date


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def yr_of_birth(cls, name, birth_yr):
        return cls(name,date.today().year-birth_yr)

    def display(self):
        print(f'Name:{self.name}\nAge:{self.age}')


s1 = Student('Astral', 22)
s1.display()

s2 = Student.yr_of_birth('Rebel', 1995)
s2.display()