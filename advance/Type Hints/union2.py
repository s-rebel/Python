from typing import Union
x: Union[int,None]
x=int
print(x)
x=None
print(x)

'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:3: error: Incompatible types in assignment (expression has type "Type[int]", variable has type "Optional[int]")
Found 1 error in 1 file (checked 1 source file)'''