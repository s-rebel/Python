code="""
z=x+y
"""
x=10
y=20
exec(code,{'x':x,'y':y})
# this time you don’t have access to z after the call to exec(). Why? Because you’re using a custom dictionary to provide an execution scope to exec() rather than falling back to your current scope.
#print(z)