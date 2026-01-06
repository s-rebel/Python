import re
s='Learning python is very easy'
m=re.search('^Learn',s)
if m!=None:
	print('Target str starts with Learn')
else:
	print('Target str not starts with Learn')
