class bank_account:
    def __init__(self, balance,transaction):
        self.balance = balance
        self.transaction = transaction
    def balance_after_withdrawal_or_deposit(self):
        if(self.balance>=self.transaction):
            print(f"the balance in your account after withdrawal is {self.balance - self.transaction}")
        else:
             print(f"the balance in your account after deposit is {self.balance + self.transaction}")
a = bank_account(500,400)
a.balance_after_withdrawal_or_deposit()



    