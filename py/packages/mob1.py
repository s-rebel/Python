from random import *
def f1():
    num=randint(6,9)
    for x in range(9):
        num=str(num)+str(randint(0,9))
    print(num)

for i in range(10):
    f1()
#By generators
