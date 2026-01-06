import os
for dirpath,dirnames,filenames in os.walk('.'):
	print('Current Working Dir Path:',dirpath)
	print('Directories:',dirnames)
	print('File Name:',filenames)
	print()
