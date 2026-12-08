class Account:
    def __init__(self, acc_no, name):
        self.acc_no = acc_no
        self.name = name


class SavingsAccount(Account):
    def __init__(self, acc_no, name, rate, balance):
        super().__init__(acc_no, name)

        self.rate = rate
        self.balance = balance

    def display(self):
        print("\nAccount Details")
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.name)
        print("Interest Rate:", self.rate)
        print("Balance:", self.balance)


acc = input("Enter Account Number: ")
name = input("Enter Account Holder Name: ")
rate = float(input("Enter Interest Rate: "))
balance = float(input("Enter Balance: "))

s = SavingsAccount(acc, name, rate, balance)

s.display()