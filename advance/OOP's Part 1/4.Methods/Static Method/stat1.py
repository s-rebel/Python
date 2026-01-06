class Test:
    '''Number of object is created for the class'''
    count=0
    def __init__(self):
        Test.count=Test.count+1

    @classmethod
    def objects(cls):
        print("Number of objects created for the class:",Test.count)#cls.count

t1=Test()
t2=Test()
t3=Test()
t4=Test()
Test.objects()
