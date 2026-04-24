class BankAccount_EBG:
    def __init__(self_EBG, balance_EBG):
        self_EBG.__balance_EBG = balance_EBG

    def deposit_EBG(self_EBG, amount_EBG):
        self_EBG.__balance_EBG += amount_EBG

    def withdraw_EBG(self_EBG, amount_EBG):
        if amount_EBG <= self_EBG.__balance_EBG:
            self_EBG.__balance_EBG -= amount_EBG
        else:
            print("Insufficient funds")

    def get_balance_EBG(self_EBG):
        return self_EBG.__balance_EBG

account_EBG = BankAccount_EBG(5000)
account_EBG.deposit_EBG(1000)
account_EBG.withdraw_EBG(2000)
print("Balance:", account_EBG.get_balance_EBG())
