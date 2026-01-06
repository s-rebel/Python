def fizzbuzz(numbers):
	mod_3=numbers % 3
	mod_5=numbers % 5
	match (mod_3, mod_5):
		case (0,0):
			return "fizzbuzz"
		case (0,_):
			return "fizz"
		case (_,0):
			return "buzz"
		case _:
			return str(numbers)
print(fizzbuzz(15))
print(fizzbuzz(9))
print(fizzbuzz(20))
