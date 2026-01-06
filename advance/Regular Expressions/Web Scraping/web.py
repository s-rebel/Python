import re,urllib
import urllib.request
sites=['https://www.google.com/','https://www.rediff.com/']
for s in sites:
	print('Searching.....',s)
	u=urllib.request.urlopen(s)
	text=u.read()
	title=re.findall('<title>.*</title>',str(text),re.I)
	print(title[0])