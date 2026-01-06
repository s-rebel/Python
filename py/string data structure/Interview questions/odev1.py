s=input("Enter the string:")

print("Characters at Even Position:")
i=0
while i<len(s):
    print(s[i],end=",")
    i+=2
print()
print("Characters at Odd Position:")
i=1
while i<len(s):
    print(s[i],end=",")
    i+=2
