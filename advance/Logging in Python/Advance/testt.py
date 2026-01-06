import logging
import student #It is executed first so student.log file created. 
logging.basicConfig(filename='test.log',level=logging.DEBUG)
logging.debug('debug msg')
logging.info('info msg')
logging.warning('warning msg')
logging.error('error msg')
logging.critical('critical msg')
