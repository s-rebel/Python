def factorial(n):
	if n<0:
		return None
	elif n==0:
		return 1
	else:
		return n*factorial(n-1)
for i in range(11):
	print(f'The factorial of {i} is {factorial(i)}')

print(factorial('Astra'))