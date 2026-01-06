import sys
class Test:
	pass
t1=Test()
t2=t1
t3=t1
t4=t1
print(sys.getrefcount(t1))#5 bcz inside python for every object one default ref var self is present.
del t2,t3,t4
#t1=None
print(sys.getrefcount(t1))#To find the number of reference variables count of an object.