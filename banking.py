class bankAccount:
    bank_name="orange bank"
    def __init__(self,owner, balance):
        if not isinstance(owner, str):
            raise TypeError("owner must be a string")
        if not isinstance(balance,int) and not isinstance(balance,float):
            raise TypeError("balance must be a number")
        if balance <0:
            raise ValueError("balance cannot be negative")
        
        self.owner = owner
        self.balance = balance

    def deposit(self,amt):
        bankAccount.isamtvalid(amt)
        self.balance += amt


    def withdraw(self,amt):
        bankAccount.isamtvalid(amt)
        if amt>self.balance:
            raise ValueError("amount insufficient")
        self.balance -= amt

    def __str__(self):
        return f"bank name: {bankAccount.bank_name}, owner: {self.owner}, balance: {self.balance}"

    @classmethod
    def change_bankname(cls, new_name):
        cls.bank_name = new_name
    
    @staticmethod
    def isamtvalid(amt):
        if not isinstance(amt,int) and not isinstance(amt,float):
            raise TypeError("amount must be a number")
        if amt <=0:
            raise ValueError("amount must be positive")
        return True

def main():

    name= input("enter name ")
    balance  = int(input("enter balance "))
    obj=bankAccount(name,balance)
    print("account created successfully")
    while True:
        print("1. deposit")
        print("2. withdraw")
        print("3. display")
        choice = int(input("enter your choice "))
        if choice == 1:
            amt = float(input("enter amount to deposit "))
            obj.deposit(amt)
            print("amount deposited successfully")
        elif choice == 2:           
            amt = float(input("enter amount to withdraw"))
            obj.withdraw(amt)
            print("amount withdrawn successfully")
        elif choice==3:
            print(obj)
        else:
            print("invalid choice")

if __name__ == '__main__':
    main() 