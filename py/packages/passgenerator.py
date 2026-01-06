from random import *
from string import *
length=int(input("Enter the length of password u want???"))
char=str(ascii)+str(digits)+str(punctuation)

password=[]

for x in range(length):
    password.append(choice(char))
print("".join(password))

