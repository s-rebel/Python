class Student:
    '''This is the Student class program'''

    def __init__(self):
        self.name='ravi'
        self.rollno=11
        self.marks=97

    def talk(self):
        print("My name is:",self.name)
        print("My rollno is:",self.rollno)
        print("My marks is:",self.marks)

s=Student()
print(s.name)
print(s.rollno)
print(s.marks)
s.talk()
