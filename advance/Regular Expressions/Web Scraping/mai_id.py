import re
s=input('Enter Mail ID to validate:')
m=re.fullmatch('\w[a-zA-Z0-9_.]*@gmail[.]com',s)
if m!=None:
	print('Mail ID Validate')
else:
	print('Mail ID not Validate')
#'\w[a-zA-Z0-9_.]*@(gmail|yahoo)[.][a-z]+'
#'\w[a-zA-Z0-9_.]*@[a-z0-9]+[.][a-z]+'
