from dataclasses import dataclass,field
from typing import List
@dataclass()
class Students:
	name:List[str] = field(default_factory=list)
	marks:List[int] = field(default_factory=list)

s1=Students()
print(s1)
s2=Students(['Astra','Rebel','Sunny','Bunny'],[10,20,30,40,50])
print(s2)
#Output:Students(name=[], marks=[])
			#Students(name=['Astra', 'Rebel', 'Sunny', 'Bunny'], marks=[10, 20, 30, 40, 50])