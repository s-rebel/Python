'''By using mypy test.py'''
def factorial(n: int) ->int:
	if n<0:
		return None
	elif n==0:
		return 1
	else:
		return n*factorial(n-1)
for x in range(11):
	print(f'The factorial of {x} is {factorial(x)}')
print(factorial('Astra'))
'''Output:C:\Users\Rebel\Desktop\Not saved>mypy test.py
test.py:3: error: Incompatible return value type (got "None", expected "int")
test.py:10: error: Argument 1 to "factorial" has incompatible type "str"; expected "int"
Found 2 errors in 1 file (checked 1 source file)'''