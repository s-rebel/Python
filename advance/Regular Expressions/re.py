import re
count=0
pattern=re.compile('ab')
matcher=pattern.finditer('abaabaaabab')
for match in matcher:
	count+=1
	print('The start index of match:',match.start())
print('The number of occurences:',count)