import re
count=0
pattern=re.compile('ab')
matcher=pattern.finditer('abaabaaabab')
for match in matcher:
	count+=1
	print(f'Start:{match.start()}\tEnd:{match.end()}\tGroup:{match.group()}')
print('No of occurences:',count)