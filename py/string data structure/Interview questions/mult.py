s=input("Enter the string:")
output=""

for x in s:
    if x.isalpha():
        alpha=x
    else:
        output=output+alpha*int(x)
print(output)
