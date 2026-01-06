from dataclasses import dataclass,field
from typing import List,Tuple
@dataclass
class Students:
	names: List[str]=field(default_factory=list)
	ages: Tuple[int,int,int]=field(default_factory=tuple)

s=Students(['Rebel','Astra','Durga'],(22,21,27))
print(s)