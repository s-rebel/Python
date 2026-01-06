s=input("Enter the string")
l=[]

for x in s:
    if x not in l:
        l.append(x)
output=''.join(sorted(l))
print(output)
