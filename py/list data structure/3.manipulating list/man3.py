l=[10,20,30,40,10,20,10,50,10]
x=int(input("Enter some number to delete:"))

while True:
    if x in l:
        l.remove(x)
    else:
        break
print(l)
