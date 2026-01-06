from customlogger import get_custom_logger
import logging
def logstudent():
	logger=get_custom_logger(logging.ERROR)#logstudentlogger
	logger.error('error msg from student module')
	logger.critical('critical msg from student module')
logstudent()