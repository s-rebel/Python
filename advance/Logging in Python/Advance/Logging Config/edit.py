import logging
import logging.config
logging.config.fileConfig("logging_config.init")
logging.config.fileConfig("logging_cconfig.init")
logger=logging.getLogger('demologger')
logger.debug('debug msg')
logger.info('info msg')
logger.warning('warning msg')
logger.error('error msg')
logger.critical('critical msg')

