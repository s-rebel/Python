import logging
import student1
logger=logging.getLogger('astra')
logger.setLevel(10)

fileHandler=logging.FileHandler('test1.log','a')
fileHandler.setLevel(10)

formatter=logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(msg)s',
												datefmt='%d:%b:%Y,%A %I:%M:%S %p')

fileHandler.setFormatter(formatter)

logger.addHandler(fileHandler)

logger.debug('debug msg')
logger.info('info msg')
logger.warning('warning msg')
logger.error('error msg')
logger.critical('critical msg')
