from typing import Callable
def sum(x,y):
	print(x+y)
def f1(f,a,b):
	f(a,b)
f1(sum,10,20)