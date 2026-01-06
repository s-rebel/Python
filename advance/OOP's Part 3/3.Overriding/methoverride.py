class P:
	def property(self):
		print('land,gold,money,bonds,etc.')
	def marriage(self):
		print('Kirti | Priyanka')
class C(P):
	def marriage(self,a):#override
		super().marriage()
		print('Kat | Emma')
c=C()
c.property()
c.marriage(1)