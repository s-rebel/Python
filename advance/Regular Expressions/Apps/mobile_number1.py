'''Mobile number starting with zero'''
import re
s=input('Enter the Number to validate:')
m=re.fullmatch('[0][6-9]\d{9}',s)
if m!= None:
	print(s,'is valid mobile number')
else:
	print(s,'is not valid mobile number')
