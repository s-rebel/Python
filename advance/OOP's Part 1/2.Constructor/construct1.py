class Employee:
    '''This is the Employers data'''
    def __init__(self,name,no,addr,phno):
        self.name=name
        self.number=no
        self.address=addr
        self.phonenumber=phno

    def data(self):
        print("Employee name:",self.name)
        print("Employee number:",self.number)
        print("Employee address:",self.address)
        print("Employee phonenumber:",self.phonenumber)
        print()

e1=Employee('ravi',101,'xyz',1234)
e2=Employee('sunny',102,'asd',5678)
e3=Employee('hunny',103,'abc',2987)
e1.data()
e2.data()
e3.data()
