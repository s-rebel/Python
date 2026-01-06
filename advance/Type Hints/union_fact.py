from typing import Union
def fact(n: Union[int,None]):
	if n<0:
		return None
	elif n==0:
		return 1
	else:
		return n*fact(n-1)
for x in range(11):
	print(f'The fact of {x} is {fact(x)}')
print(fact('Astra'))

'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:3: error: Unsupported operand types for > ("int" and "None")
test.py:3: note: Left operand is of type "Optional[int]"
test.py:8: error: Unsupported operand types for - ("None" and "int")
test.py:8: note: Left operand is of type "Optional[int]"
test.py:11: error: Argument 1 to "fact" has incompatible type "str"; expected "Optional[int]'''