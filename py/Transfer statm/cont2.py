n=[10,20,30,0,40,0,50]
for i in n:
    if i==0:
        print("We can't divide by zero")
        continue
    print("100/{}={}".format(i,100/i))
