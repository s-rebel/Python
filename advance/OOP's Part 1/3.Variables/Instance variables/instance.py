class Employee:
    def __init__(self):
        self.eno=100
        self.ename='ravi'
        self.esalary=20000

e=Employee()
print(e.__dict__)
print(e.eno)
print(e.ename)
print(e.esalary)
