data='All students are STUPIDS'
f=open('xx.txt','w')
f.write(data)
with open('xx.txt','r+')as f:
	text=f.read()
	print(text)
	print('The Current Cursor is at:',f.tell())
	f.seek(2)
	print('The Current Cursor is at:',f.tell())
	f.seek(17)
	print('The Current Cursor is at:',f.tell())
	f.write('CLEVER!')
	print('The Current Cursor is at:',f.tell())
	f.seek(0)
	text=f.read()
	print('The data after modification')
	print(text)



