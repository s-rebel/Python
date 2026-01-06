class Student:
    '''Setter and Getter Methods'''
    def setName(self,name):
        self.name=name

    def getName(self):
        return self.name

    def setMarks(self,marks):
        self.marks=marks

    def getMarks(self):
        return self.marks
l=[]
n=int(input('Enter the number of student:'))
for i in range(n):
    s=Student()
    name=input("Enter the name of student:")
    marks=int(input("Enter the marks of student:"))
    s.setName(name)
    s.setMarks(marks)
    l.append(s)
print(l)
for s in l:#by using reference variable 's' we can access each elements in list 'l'.
    print('Student name:',s.getName())
    print('Student marks:',s.getMarks())
    print()
