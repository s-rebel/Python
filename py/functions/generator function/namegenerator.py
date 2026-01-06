from random import *
import time
def namegenerator():
	alphabets='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
	while True:
		name=' '
		for x in range(6):
			name+=choice(alphabets)
		yield name
for i in namegenerator():
	time.sleep(2)
	print(i)
