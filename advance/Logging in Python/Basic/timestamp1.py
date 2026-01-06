import logging
logging.basicConfig(format='%(asctime)s:%(levelname)s:%(msg)s',
datefmt='%d/%m/%Y %I:%M:%S %p')
logging.debug('debug msg')
logging.info('info msg')
logging.warning('warning msg')
logging.error('error msg')
logging.critical('critical msg')
