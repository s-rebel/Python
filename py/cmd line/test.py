from sys import argv

print("The number of cmd lines",len(argv))
print("The list of cmd lines",argv)
print("The cmd lines 1 by 1")

for x in argv:
    print(x)
