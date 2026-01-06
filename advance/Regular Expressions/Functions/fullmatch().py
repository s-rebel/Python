import re
s=input('Enter the pattern to match:')
m=re.fullmatch(s,'abcdefghijklmn')
if m!=None:
	print('Fullmatch is available')
else:
	print('Fullmatch not available')