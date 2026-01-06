from typing import Callable
def sum(x: int,y: int) ->None:
	print(x+y)
def f1(f: Callable[[int,int],None],a:int,b:int) ->None:
	f(a,b)

f1(sum,10,20)