class Account:
    def __init__(self, name, account_number, pin, balance=0, daily_limit=1000):
        self.name = name
        self.account_number = account_number
        self.pin = pin
        self.balance = balance
        self.daily_limit = daily_limit
        self.daily_withdrawn = 0

    def verify_pin(self, entered_pin):
        return self.pin == entered_pin

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount:.2f}. Current balance: ${self.balance:.2f}")
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return
        if amount > self.balance:
            print("Insufficient balance.")
        elif self.daily_withdrawn + amount > self.daily_limit:
            print("Daily withdrawal limit exceeded.")
        else:
            self.balance -= amount
            self.daily_withdrawn += amount
            print(f"Withdrew ${amount:.2f}. Current balance: ${self.balance:.2f}")

    def check_balance(self):
        print(f"Current balance: ${self.balance:.2f}")


class ATM:
    def __init__(self, account):
        self.account = account

    def authenticate(self):
        for _ in range(3):
            entered_pin = input("Enter PIN: ")
            if self.account.verify_pin(entered_pin):
                print("PIN verified successfully.")
                return True
            else:
                print("Incorrect PIN. Try again.")
        print("Authentication failed.")
        return False

    def menu(self):
        while True:
            print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                self.account.check_balance()
            elif choice == "2":
                amount = float(input("Enter deposit amount: "))
                self.account.deposit(amount)
            elif choice == "3":
                amount = float(input("Enter withdrawal amount: "))
                self.account.withdraw(amount)
            elif choice == "4":
                print("Thank you for using the ATM.")
                break
            else:
                print("Invalid choice.")


def main():
    user_account = Account("John Doe", "12345678", "1234", balance=5000, daily_limit=1000)
    atm_machine = ATM(user_account)
    if atm_machine.authenticate():
        atm_machine.menu()


if __name__ == "__main__":
    main()