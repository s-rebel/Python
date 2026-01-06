import re
s=input('Enter the pattern to search:')
m=re.search(s,'abaabaaab')
if m!=None:
	print('Search is available for the given pattern')
	print(f'The Pattern is available at Start Index:{m.start()} & End Index:{m.end()}')
else:
	print('Search is not available')