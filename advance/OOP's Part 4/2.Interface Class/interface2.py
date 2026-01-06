from abc import *
class DBInterface(ABC):
	@abstractmethod
	def connect(self):pass
	@abstractmethod
	def disconnect(self):pass
class Oracle(DBInterface):
	def connect(self):
		print('Connecting the oracle database')
	def disconnect(self):
		print('Disconnecting the oracle database')
class MySql(DBInterface):
	def connect(self):
		print('Connecting the MySql database')
	def disconnect(self):
		print('Disconnecting the MySql database')
dbname=input('Enter the database name:')
classname=globals()[dbname]
x=classname()
x.connect()
x.disconnect()
