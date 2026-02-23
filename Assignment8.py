class Payment:
    def pay(self, amount):
        raise NotImplementedError("Subclasses must implement pay method")


class CreditCardPayment(Payment):
    def __init__(self, card_number, card_holder, cvv):
        self.card_number = card_number
        self.card_holder = card_holder
        self.cvv = cvv

    def pay(self, amount):
        print(f"Paid ${amount:.2f} using Credit Card {self.card_number[-4:]}")


class UPIPayment(Payment):
    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        print(f"Paid ${amount:.2f} using UPI ID {self.upi_id}")


class WalletPayment(Payment):
    def __init__(self, wallet_name, wallet_balance):
        self.wallet_name = wallet_name
        self.wallet_balance = wallet_balance

    def pay(self, amount):
        if amount > self.wallet_balance:
            print(f"Insufficient balance in {self.wallet_name} wallet.")
        else:
            self.wallet_balance -= amount
            print(f"Paid ${amount:.2f} using {self.wallet_name} wallet. Remaining balance: ${self.wallet_balance:.2f}")


def main():
    payments = [
        CreditCardPayment("1234-5678-9012-3456", "Alice", "123"),
        UPIPayment("alice@upi"),
        WalletPayment("PayPal", 200)
    ]

    amounts = [150, 75, 50]

    for payment_method, amount in zip(payments, amounts):
        payment_method.pay(amount)


if __name__ == "__main__":
    main()