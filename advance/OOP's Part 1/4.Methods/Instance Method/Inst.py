class Student:
    '''Student Information'''
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        self.info()#Calling within the class by using self

    def info(self):
        print('Hi',self.name)
        print('Your Marks are',self.marks)
        self.grade()#Calling within the class by using self

    def grade(self):
        if self.marks>70:
            print("First class")
        elif self.marks>50:
            print('Secound class')
        elif self.marks>35:
            print('Third class')
        else:
            print('Failed')
        print()

s=Student('Astra',55)
s1=Student('Sunny',99)
#s.info()#Calling within the class by using object reference variable
#s.grade()
