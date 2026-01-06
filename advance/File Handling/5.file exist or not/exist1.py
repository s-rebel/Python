import os
fname=input('Enter the Filename:')
if os.path.isfile(fname):
	print('File Exists:',fname)
	f=open(fname,'r')
	print('The content of file is:')
	text=f.read()
	print(text)
	f.close()
else:
	print('File Not Found:',fname)

