#input-a2b4c2 output-acbfce

s=input("Enter the string:")
output=""
for x in s:
    if x.isalpha():
        output=output+x
        alpha=x
    else:
        output=output+chr(ord(alpha)+int(x))
print(output)
