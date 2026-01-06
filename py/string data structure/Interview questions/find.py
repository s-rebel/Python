s=input("Enter the string:")
sub=input("Enter the substring:")
i=s.find(sub)

if i==-1:
    print(sub,"substring is not available")
while i!=-1:
    print(sub,"substring is available at",i)
    i=s.find(sub,i+len(sub),len(s))
print("The number of ocuurences",s.count(sub))
