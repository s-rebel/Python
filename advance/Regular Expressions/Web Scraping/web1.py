import re,urllib
import urllib.request
u=urllib.request.urlopen('https://www.accenture.com/in-en/about/contact-us')
text=u.read()
numbers=re.findall('[1  ][(][0-9]{3}[)  ][0-9]{3}[-][0-9]{4}',str(text))
for n in numbers:
	print(n)
#1 (877) 889-9009