code="""
z=x+y
"""

x=10
y=20

exec(code)
# Names in code are available in the current scope
print(z)