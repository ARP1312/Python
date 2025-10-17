class Account:

    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc
        print("your current balance = ",self.balance)
        print("your Account no = ",self.account_no)


    def debit (self,amt):
        self.ammount = amt
        self.balance -= self.ammount
        print("Your current balance is", self.balance, "the", self.ammount," is debited from your account")

    def credit (self,amt):
        self.ammount = amt
        self.balance += self.ammount
        print("Your current balance is", self.balance, "the", self.ammount," is credit in your account")




acc1 = Account(10000,12345)

acc1.debit(500)

acc1.credit(50000)
