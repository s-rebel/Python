import logging
logging.basicConfig(filename='ak.txt',level=10,format='%(asctime)s:%(levelname)s:%(msg)s',
datefmt='%d/%b/%Y,%A %I:%M:%S %p')
logging.info('A new request came')
try:
	x=int(input('Enter First Number:'))
	y=int(input('Enter Second Number:'))
	print(x/y)
except (ZeroDivisionError,ValueError)as x:
	print('Error Occured')
	logging.exception(x)
logging.info('Request completed Successfully')

