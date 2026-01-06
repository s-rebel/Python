def sum(name,*n):
    print("Normal Argument Value:",name)
    total=0
    for x in n:
        total=total+x
    print("The sum",total)

sum("Ravi",10,20,30,40,60)
