from zipfile import *
f=ZipFile('file.zip','w',ZIP_DEFLATED)
f.write('cricketers.txt')
f.write('footballers.txt')
f.write('bollywood.txt')
f.close()
print('file.zip created successfully')
