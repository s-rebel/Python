from typing import List
l: List[int]=[]
l.append(10)
l.append(20)
l.append(30)
l.append(40)
l.append('Astra')
print(l)
'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:7: error: Argument 1 to "append" of "list" has incompatible type "str"; expected "int"
Found 1 error in 1 file (checked 1 source file)'''
