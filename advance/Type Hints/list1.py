from typing import List
def getnames() ->List[str]:
	names: List[str]=[]
	names.append('Astra')
	names.append('Rebel')
	names.append('Sunny')
	names.append(10.25)
	return names

name=getnames()
for x in name:
	print(f'The name {x} contains {len(x)} characters')

#Output:test.py:7: error: Argument 1 to "append" of "list" has incompatible type "float";expected "str"
#Found 1 error in 1 file (checked 1 source file)