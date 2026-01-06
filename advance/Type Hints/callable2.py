from typing import Callable
def sum(x,y):
	print(x+y)
def f1(f: Callable[[int,int],None],a:int,b:int) ->None:
	f(a,b)

f1(sum,10,20)