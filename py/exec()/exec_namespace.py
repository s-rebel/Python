code="""
z=x+y
print(f"{z=}")
"""
x=10
def m1():
	y=20
	exec(code,{"x":x,"y":y})

m1()