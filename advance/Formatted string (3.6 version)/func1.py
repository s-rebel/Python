def f1(x,y,z):
	max=x if x>y and x>z else y if y>z else z
	return max
x=int(input('Enter First Value:'))
y=int(input('Enter Second Value:'))
z=int(input('Enter Third Value:'))
print(F'The maximum number between {x},{y} and {z} is {f1(x,y,z)}')

