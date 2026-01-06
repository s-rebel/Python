from typing import Optional
def f1(x: int) ->Optional[int]:
	if x>10:
		return None
	else:
		return x
print(f1(10))