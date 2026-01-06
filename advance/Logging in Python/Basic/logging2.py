import logging
logging.basicConfig(filename='log.txt',level=logging.DEBUG)
print('Logging Module Demo')
logging.debug('Debug msg')
logging.info('Info msg')
logging.warning('Warning msg')
logging.error('Error msg')
logging.critical('critical msg')
