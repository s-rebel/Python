s=input("Enter the string:")
output=""

for x in s:
    if x not in output:
        output=output+x
print(output)
