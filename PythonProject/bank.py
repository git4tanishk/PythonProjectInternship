class bank():
    def __init__(self,name):
        self.name=name
        self.balance_amount=0
    
    def deposit(self,amount):
        self.balance_amount+=amount
        print(f"deposited money ==> {amount}")
    
    def withdraw(self,amount):
        if amount>self.balance_amount:
            print("insufficient bank balance ")
        else:
            self.balance_amount-=amount
            print(f"current bank balance left {self.balance_amount}")

    def balance(self):
        print(f"Bank balance ==> {self.balance_amount}")

Acc_tanishk=bank('tanishk')
Acc_tanishk.deposit(100)
Acc_tanishk.withdraw(80)
Acc_tanishk.balance()
Acc_tanishk.deposit(100)
Acc_tanishk.balance()
