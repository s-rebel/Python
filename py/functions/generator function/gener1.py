def countdown(num):
    print("Start countdown")
    while num>0:
        yield num
        num=num-1
values=countdown(10)
for x in values:
    print(x)
