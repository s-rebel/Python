def fizzbuzz(numbers):
	mod_3=numbers % 3
	mod_5=numbers % 5
	if (mod_3 and mod_5):
		return "fizzbuzz"
	elif(mod_3):
		return "fizz"
	elif(mod_5):
		return "buzz"
	else:
		return str(numbers)
print(fizzbuzz(20))