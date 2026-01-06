import re
s='Learning python is very easy'
m=re.search('easy$',s)
if m!=None:
	print('Target str ends with easy')
else:
	print('Target str not ends with easy')
