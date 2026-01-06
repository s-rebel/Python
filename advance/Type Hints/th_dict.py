from typing import Dict
d: Dict[int,str]={}
d[11]='Astra'
d[22]='Rebel'
d[33]='Sunny'
d[44]='Bunny'
d['X']='Y'
print(d)
'''Output:test.py:7: error: Invalid index type "str" for "Dict[int, str]"; expected type "int"
Found 1 error in 1 file (checked 1 source file)'''