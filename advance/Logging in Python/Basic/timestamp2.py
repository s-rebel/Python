import logging
logging.basicConfig(format='%(asctime)s:%(levelname)s:%(msg)s',
datefmt='%d/%m/%Y %H:%M:%S')
logging.debug('debug msg')
logging.info('info msg')
logging.warning('warning msg')
logging.error('error msg')
logging.critical('critical msg')
