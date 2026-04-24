class Payment_EBG:
    def pay_EBG(self_EBG):
        print("Processing payment")

class CashPayment_EBG(Payment_EBG):
    def pay_EBG(self_EBG):
        print("Payment made using cash")

class CardPayment_EBG(Payment_EBG):
    def pay_EBG(self_EBG):
        print("Payment made using credit card")

payments_EBG = [CashPayment_EBG(), CardPayment_EBG()]
for p_EBG in payments_EBG:
    p_EBG.pay_EBG()
