import sys
class Customer:
    """The Bank Application"""
    bankname='Astral Bank'#Static Variable
    def __init__(self,name,balance=0.0):#Instance Variable
        self.name=name
        self.balance=balance

    def deposit(self,amount):#Instance Variable
        self.balance=self.balance+amount
        print("The balance is:",self.balance)

    def withdraw(self,amount):#Instance Variable
        if amount > self.balance:
            print("Insufficient fund")
            sys.exit()
        self.balance=self.balance-amount
        print("The balnce after withdraw:",self.balance)

print("Welcome To",Customer.bankname)
name=input("Enter your name:")
c=Customer(name)
while True:
    print('d-Deposit \nw-Withdraw \ne-Exit')
    option=input('Choose your option').lower()
    if option=='d':
        amount=float(input("Enter the amount to deposit"))
        c.deposit(amount)
    elif option=='w':
        while True:
            amount=float(input("Enter the amount to withdraw"))
            if not(amount>0 and amount%100==0):
                print('Amount not in multiples of 100')
            else:
                break
        c.withdraw(amount)
    elif option=='e':
        print('Thanks for banking')
        sys.exit()
    else:
        print('Invalid option...Please choose valid option')
