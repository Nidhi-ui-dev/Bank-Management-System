
#Create Bank Accounts Using User Input


import json


class BankAccount:

    def __init__(self, name, balance):
        self.transactions=[]
        self.name = name
        self.balance = balance

    def show_details(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


#adding a deposit method
    def deposit(self, deposit_amount):
    
             if deposit_amount <= 0:
              print("Enter a valid deposit amount!")
             else:
              self.balance += deposit_amount
              self.transactions.append(f"Deposited: ₹{deposit_amount}")
              print("Amount deposited successfully!")



#method to withdraw money 

    def withdraw(self, withdrawal_amount):

     if withdrawal_amount <= 0:
        print("Enter a valid withdrawal amount!")

     elif withdrawal_amount > self.balance:
        print("Insufficient balance!")

     else:
        self.balance -= withdrawal_amount
        self.transactions.append(f"Withdrawn: ₹{withdrawal_amount}")
        print("Money withdrawn successfully!")


#method to check account balance
    def check_balance(self):
     print("Currrent Account Balance:", self.balance)

#Create a transaction history method
    def show_transactions(self):
     print("\nTRANSACTION HISTORY")
     for transaction in self.transactions:
        print(transaction)

#2. Adding a save method inside  BankAccount class
    def save_account(self):
     data = {
        "name": self.name,
        "balance": self.balance,
        "transactions": self.transactions
    }

     with open("bank_data.json", "w", encoding="utf-8") as file:
      json.dump(data, file, indent=4, ensure_ascii=False)
    print("Account saved successfully!")
       



name = input("Enter account holder name: ")
balance = int(input("Enter initial balance: "))


account1 = BankAccount(name, balance)

account1.show_details()

try:
 deposit_amount=int(input("Enter the amount to deposit: "))
 account1.deposit(deposit_amount)

except ValueError:
    print("Please enter numbers only!")

# account1.deposit(deposit_amount)
try:
 withdrawel_amount=int(input("enter amount to withdraw: "))
 account1.withdraw(withdrawel_amount)

except ValueError:
    print("Please enter numbers only!")


# account1.withdraw(withdrawel_amount)

account1.check_balance()
account1.show_transactions()
account1.save_account()

