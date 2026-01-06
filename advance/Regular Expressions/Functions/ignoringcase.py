import re
s='Learning python is very easy'
m=re.search('easy$',s,re.IGNORECASE)
if m!=None:
	print('Target str ends with easy with Ignoring case')
else:
	print('Target str not ends with easy with Ignoring case')
