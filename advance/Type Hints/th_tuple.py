from typing import Tuple
t: Tuple[int]=10,20,30,'Astra'
print(t)
'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:2: error: Incompatible types in assignment (expression has type "Tuple[int, int, int, str]", variable has type "Tuple[int]")
Found 1 error in 1 file (checked 1 source file)'''