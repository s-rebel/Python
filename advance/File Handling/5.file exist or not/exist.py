import os,sys
fname=input('Enter the Filename:')
if os.path.isfile(fname):
	print('File Exists:',fname)
	f=open(fname,'r')
else:
	print('File Not Found:',fname)
	sys.exit(0)
print('The content of file is:')
text=f.read()
print(text)