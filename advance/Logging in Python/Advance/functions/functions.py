from customlogger import get_custom_logger
import logging
def f1():
	logger=get_custom_logger(logging.DEBUG)#f1 logger
	logger.debug('debug msg from f1 function')
	logger.info('info msg from f1 function')
	logger.warning('warning msg from f1 function')
	logger.error('error msg from f1 function')
	logger.critical('critical msg from f1 function')

def f2():
	logger=get_custom_logger(logging.WARNING)#f2 logger
	logger.debug('debug msg from f2 function')
	logger.info('info msg from f2 function')
	logger.warning('warning msg from f2 function')
	logger.error('error msg from f2 function')
	logger.critical('critical msg from f2 function')

def f3():
	logger=get_custom_logger(logging.ERROR)#f3 logger
	logger.debug('debug msg from f3 function')
	logger.info('info msg from f3 function')
	logger.warning('warning msg from f3 function')
	logger.error('error msg from f3 function')
	logger.critical('critical msg from f3 function')
f1()
f2()
f3()
