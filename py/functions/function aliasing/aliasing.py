def f1(name):
    print(name,"good night")

f2=f1
f1("ravi")
f2("sunny")

print(id(f1))
print(id(f2))

