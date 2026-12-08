class Payment:
    def make_payment(self):
        print("Processing Payment")


class CreditCardPayment(Payment):
    def make_payment(self):
        print("Payment through Credit Card")


class UPIPayment(Payment):
    def make_payment(self):
        print("Payment through UPI")


p1 = CreditCardPayment()
p2 = UPIPayment()

p1.make_payment()
p2.make_payment()