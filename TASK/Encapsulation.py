class Bank:
    def __init__(self,name,total):
        self.name=name
        self.__total=total
    
    def withdraw(self,amount):
        if amount<=self.__total:
            self.__total-=amount
        else:
            print("Insufficent balance")

    def deposit(self,amount):
        if amount<0:
            print("Money can't be negative")
        else:
            self.__total+=amount
    
    def disp(self):
        return self.__total
    
sk=Bank("Sayooj",1200)
print("Total amount before withdraw:",sk.disp())
sk.withdraw(200)
print("Total amount after withdraw:",sk.disp()) 
sk.deposit(2000)
print(f"Total amount after deposit:{sk.disp()} Name of the owner:{sk.name} ")
        