l=[10,20,30,400,50]

for i in l:
    if i>=400:
        print("Item not prcessing")
        break
    print(i)
else:
    print("The list successfully executed")
print("Out of loop executed")
