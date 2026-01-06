from dataclasses import make_dataclass
A=make_dataclass(
								'A',[
									('name',str),
									('id',int),
									('marks',int)
								     ]
								)
a=A('Astra',1717,80)
print(a)