import csv
with open('emp.csv','r') as f:
	r=csv.reader(f)
	data = list(r)
	for lines in data:
		for words in lines:
			print(words,'\t',end='')
		print()