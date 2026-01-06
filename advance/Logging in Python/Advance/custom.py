import logging
#Creation of logger object & set loglevel
logger=logging.getLogger('astralogger')
logger.setLevel(logging.ERROR)
#Creation of Handler Object
consoleHandler=logging.StreamHandler()
consoleHandler.setLevel(logging.WARNING)
#Creation of Formatter Object
formatter=logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(msg)s',
												'%d/%m/%Y,%A %I:%M:%S %p')
#Add Formatter to Handler
consoleHandler.setFormatter(formatter)
#Add Handler to Logger
logger.addHandler(consoleHandler)
#Write message by using logger object
logger.debug('debug msg')
logger.info('info msg')
logger.warning('warning msg')
logger.error('error msg')
logger.critical('critical msg')
