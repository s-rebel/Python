import logging
import logging.config
logging.config.fileConfig("logging.init")
#logger=logging.getLogger('astral')
logger=logging.getLogger('rebel')
logger=logging.getLogger('astral')
logger.debug('debug msg')
logger.info('info msg')
logger.warning('warning msg')
logger.error('error msg')
logger.critical('critical msg')

#The last logger get executed