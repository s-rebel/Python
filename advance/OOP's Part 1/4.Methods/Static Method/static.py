class Test:
	'''Using staticmethod'''
	 @staticmethod
	 def m1(x,y):
		 print('The sum:',(x+y))
	 
	 @staticmethod
	 def m2(x,y):
		 print('The power division:',(x//y))

	 @staticmethod
	 def m3(x,y):
		 print('The average:',(x+y)/2)

Test.m1(10,20)
Test.m2(100,20)
Test.m3(10,20)

