import logging
logger=logging.getLogger('astra')
logger.setLevel(40)

fileHandler=logging.FileHandler('student1.log','w')
fileHandler.setLevel(40)

formatter=logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(msg)s',
												datefmt='%d:%b:%Y,%A %I:%M:%S %p')

fileHandler.setFormatter(formatter)

logger.addHandler(fileHandler)

logger.error('error msg')
logger.critical('critical msg')
