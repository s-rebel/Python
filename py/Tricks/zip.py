names=["Astra","Rebel","Sunny","Bunny"]
ids=[11,12,13,14]
pieces=[212,313,414,515]
zip(names,ids,pieces)
print(list(zip(names,ids,pieces,strict=True)))
ids=ids[:-1]
#print(list(zip(names,ids,pieces,strict=True)))
from itertools import zip_longest
print(list(zip_longest(names,ids,pieces)))
print(list(zip_longest(names,ids,pieces,fillvalue=0)))





#Output:
#[('Astra', 11, 212), ('Rebel', 12, 313), ('Sunny', 13, 414), ('Bunny', 14, 515)]
#ValueError: zip() argument 2 is shorter than argument 1
#[('Astra', 11, 212), ('Rebel', 12, 313), ('Sunny', 13, 414), ('Bunny', None, 515)]
#[('Astra', 11, 212), ('Rebel', 12, 313), ('Sunny', 13, 414), ('Bunny', 0, 515)]