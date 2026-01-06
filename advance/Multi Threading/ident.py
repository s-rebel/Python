from threading import *
def display():
	print('Child Thread Ident No:',current_thread().ident)
t=Thread(target=display,name='astra')
t.start()
print('Main Thread Ident No:',current_thread().ident)
print('Child Thread Ident No:',t.ident)
