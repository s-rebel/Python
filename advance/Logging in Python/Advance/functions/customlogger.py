import logging
import inspect
def get_custom_logger(level):
	function_name=inspect.stack()[1][3]
	logger_name=function_name+'logger'
	logger=logging.getLogger(logger_name)
	logger.setLevel(level)
	fileHandler=logging.FileHandler(f'{function_name}.log','a')
	fileHandler.setLevel(level)
	formatter=logging.Formatter('%(asctime)s-%(name)s-%(levelname)s-%(msg)s',
													datefmt='%d/%b/%Y,%A %I:%M:%S %p')
	fileHandler.setFormatter(formatter)
	logger.addHandler(fileHandler)
	return logger