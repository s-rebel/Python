from customlogger import get_custom_logger
import logging
def logtest():
	logger=get_custom_logger(logging.DEBUG)#logtestlogger
	logger.debug('debug msg from test module')
	logger.info('info msg from test module')
	logger.warning('warning msg from test module')
	logger.error('error msg from test module')
	logger.critical('critical msg from test module')
logtest()