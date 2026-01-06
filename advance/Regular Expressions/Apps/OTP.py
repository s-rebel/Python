'''6 digits OTP validator'''
import re
s=input('Enter the Number to validate:')
m=re.fullmatch('[0-9]\d{5}',s)
if m!= None:
	print(s,'is valid OTP number')
else:
	print(s,'is not valid OTP number')
