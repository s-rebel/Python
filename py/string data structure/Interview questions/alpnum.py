s=input("Enter some string:")
s1=s2=""
for x in s:
    if x.isalpha():
        s1=s1+x
    else:
        s2=s2+x
output=''.join(sorted(s1))+''.join(sorted(s2))
print(output)
