import sys
#d={1:2,3:4}
class P:
	def __init__(self,x,y,z,a):
		self.x=x
		self.y=y
		self.z=z
		self.a=a
p=P(1,2,3,4)
print(sys.getsizeof(p.x))
print(sys.getsizeof(p.y))
print(sys.getsizeof(p.z))
print(sys.getsizeof(p.a))
