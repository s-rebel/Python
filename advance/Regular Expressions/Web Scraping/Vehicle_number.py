import re
s=input('Enter Vehicle Number to validate:')
m=re.fullmatch('MH[0-4][0-9][A-Z]{2}\d{4}',s)
if m!=None:
	print('Vehicle Number is Valid')
else:
	print('Vehicle Number not Valid')
