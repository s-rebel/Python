class Student:

    def __init__(self,name,rollno,marks):
        self.name=name
        self.rollno=rollno
        self.marks=marks
        print(id(self))#Proof that self pointing to current object

    def talk(self):
        print("My name is:",self.name)
        print("My rollno is:",self.rollno)
        print("My marks is:",self.marks)
        print(id(self))#Proof that self pointing to current object


s1=Student('ravi',12,89)
s1.talk()
print(id(s1))#Proof that self pointing to current object

#s2=Student('sunny',50,55)
#s2.talk()
#print(id(s2))#Proof that self pointing to current object

