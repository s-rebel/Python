d={}
n=int(input("Enter the number of student:"))

for x in range(n):
    name=input("Enter the student name:")
    marks=int(input("Enter the student marks:"))
    d[name]=marks

while True:
    name=input("Enter the name of student for marks:")
    marks=d.get(name,-1)
    if marks==-1:
        print("Student is not found")
    else:
        print("The student is",name,"and his marks",marks)
    option=input("Do you want to find other student marks [Yes|No]")
    if option=="No":
        break
print("Thanks for using the database")
