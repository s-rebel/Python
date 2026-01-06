import os,sys
fname=input('Enter the filename:')
if os.path.isfile(fname):
	print(f'{fname} found')
	f=open(fname,'r')
else:
	print(f'{fname} not found')
	sys.exit(0)
lcount=wcount=ccount=0
for lines in f:
	lcount=lcount+1
	words=lines.split()
	wcount=wcount+len(words)
	ccount=ccount+len(lines)
print('The number of lines in file:',lcount)
print('The number of words in file:',wcount)
print('The number of characters in file:',ccount)
