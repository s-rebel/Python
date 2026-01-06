from dataclasses import make_dataclass,is_dataclass
A=make_dataclass(
								'A',[
									('name',str),
									('id',int),
									('marks',int)
								     ]
								)
a=A('Astra',1717,80)
print(a)
print(is_dataclass(a)) and not isinstance(b,type)