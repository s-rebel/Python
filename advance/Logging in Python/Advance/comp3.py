import logging
#Creation of logger object & set loglevel
logger=logging.getLogger('astralogger')
logger.setLevel(logging.DEBUG)
#Creation of Handler Object
consoleHandler=logging.StreamHandler()
consoleHandler.setLevel(logging.WARNING)
fileHandler=logging.FileHandler('file1.log',mode='a')
fileHandler.setLevel(logging.INFO)
#Creation of Formatter Object
formatter1=logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(msg)s',
												'%d/%m/%Y,%A %I:%M:%S %p')
formatter2=logging.Formatter('%(asctime)s-%(msg)s',
												'%d/%b/%Y,%A %I:%M:%S %p')
#Add Formatter to Handler
consoleHandler.setFormatter(formatter1)
fileHandler.setFormatter(formatter2)
#Add Handler to Logger
logger.addHandler(consoleHandler)
logger.addHandler(fileHandler)
#Write message by using logger object
logger.debug('debug msg')
logger.info('info msg')
logger.warning('warning msg')
logger.error('error msg')
logger.critical('critical msg')
