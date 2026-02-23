class Bank:

    def __init__(self,owner,balance=0):
        self.__owner=owner
        self.__balance=balance
    
    def deposit(self,amount):
        if amount<0:
            print("Amount must be positive")
        else:
            self.__balance+=amount
            print(f"${amount} is deposited")

    def withdraw(self,amount):
        if amount>self.__balance:
            print("Insuffiecient Balance")
        elif amount<0:
            print("Amount can't be negative")
        else:
            self.__balance-=amount
            print(f"${amount} is withdrawn")

    def check_balance(self):
        print(f"Current balance is {self.__balance}")
account=Bank("SK",100)
account.deposit(200)
account.withdraw(200)
account.check_balance()