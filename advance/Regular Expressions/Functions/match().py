import re
s=input('Enter the pattern to match:')
m=re.match(s,'abcdefghijklmn')
if m!=None:
	print('Match is available for the given pattern')
	print(f'Index-Start:{m.start()}....End:{m.end()}')
else:
	print('Match not found')