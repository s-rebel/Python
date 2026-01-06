l=[10,20,30,40]
m=[30,40,50,60]

n=[x for x in l if x not in m]
print(n)

o=[x for x in l if x in m]
print(o)
