rec={}
n=int(input("Enter the number of students:"))

for i in range(n):
    name=input("Enter the name of student:")
    marks=int(input("Enter the marks of student:"))
    rec[name]=marks
print("Name",'\t\t',"Marks")
print("#"*30)

for k in rec:
    print(k,'\t\t',rec[k])
