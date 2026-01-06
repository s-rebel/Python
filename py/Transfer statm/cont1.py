list=[10,20,30,40,500,70,80,600,90]

for item in list:
    if item>400:
        print("It's above the list")
        continue
    print("Available items:",item)
