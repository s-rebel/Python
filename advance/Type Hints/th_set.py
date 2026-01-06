from typing import Set
s: Set[int]=set()
s.add(10)
s.add(20)
s.add(30)
s.add(40)
s.add('Astra')
print(s)
'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:7: error: Argument 1 to "add" of "set" has incompatible type "str"; expected "int"
Found 1 error in 1 file (checked 1 source file)'''