from typing import Union
def f1(x: Union[int,float]) ->None:
	print(x)

f1(10)
f1(10.25)
f1('Astra')
'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:7: error: Argument 1 to "f1" has incompatible type "str"; expected "Union[int, float]"
Found 1 error in 1 file (checked 1 source file)'''
