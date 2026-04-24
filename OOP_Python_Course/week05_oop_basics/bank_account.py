class BankAccount:
    def __init__(self, account_name, balance):
        self.account_name_EBG = account_name
        self.balance_EBG = balance

    def deposit(self, amount):
        self.balance_EBG += amount
        print("Deposit successful")

    def withdraw(self, amount):
        if amount <= self.balance_EBG:
            self.balance_EBG -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    def display_balance(self):
        print("Balance:", self.balance_EBG)


account = BankAccount("Juan", 5000)
account.deposit(1000)
account.withdraw(2000)
account.display_balance()
