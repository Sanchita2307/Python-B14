# hdfc bank
# acc holder
  # - name
  # - account number
  # - balance
  # - type of account
# deposit
# withdraw
# statement
# balance check
# loan
# new pin set

import random
class Bank:
    name = "HDFC Bank" # class level varaible 
    def __init__(self, name, acc_type,atm_pin, bal = 5000): # initializer/consturctor 
        
        self.account_name = name           # instance variables
        self.account_type = acc_type
        self.balance = bal
        self.pin = atm_pin
        self.account_statement = [] # list for account statements
        self.account_number = self.generate_account_no() # generate_account_no() method calling

    def generate_account_no(self):
        # print(f"Congratulations ! Your account number {random.randint(1000000000,9999999999)}")
        accno = random.randint(10000000,99999999)
        return accno # accno will be retruned to self.account_number

    def show_details(self): # instance method
        print(f"""
Account Number:-{self.account_number}
Account Name:-{self.account_name}
Account_type:-{self.account_type}   
Account Balance:-{self.balance}""")

    def show_balance(self):
        print(f"Available balace is:-{self.balance}")

    def deposit(self,amt):
        self.balance+=amt
        print("Amount depositted Successfully!")
        self.account_statement.append(f"Credit:- {amt} Available Balance:- {self.balance}")
        self.show_balance()

    def withdraw(self,amt):
        if amt>self.balance:
            print("Insufficient balance")
        else:
            self.balance-=amt
            print("Amount withdrawn Successfully!")
            self.account_statement.append(f"Debit:- {amt} Available Balance;- {self.balance}")
            self.show_balance()
    
    def show_statement(self):
        # print(self.account_statement) # o/p in list format
        for i in self.account_statement: # to print o/p in user readbale format
            print(i)

    def last_few_statements(self,number):
        # print(self.account_statement[0:number])
        for i in self.account_statement[0:number]: # user readable format 
            print(i)

    def update_pin(self, new_pin):
        if len(str(new_pin))!=4:
            print("New Pin should be of 4 digits !")
        elif not str(new_pin).isdigit():
            print("Enter numbers only")
        elif str(new_pin) in "0123456789" or str(new_pin) in "9876543210":
            print("PIN can't be sequential, enter a complicated one!")
        else:
            self.pin = new_pin # updating pin
            print("Pin updated successfully!")

    def check_loan_eligibility(self,ln_amt):
        if ln_amt > 4*self.balance:
            print("you're not eligible for loan")
        else:
            print(f"Congratulations {self.account_name}! The loan amount of {ln_amt} has been sanctioned to your account!")

# Bank class obj creation
bank_obj = Bank("Sanchita Jain", "Savings", 4568, 100000) # object instance

# atm logics
count = 0 # counter to introduce number of attempts
while True:
    print(f"Welcome to {Bank.name} !")
    user_pin = int(input("Enter your pin:- "))
    if user_pin != bank_obj.pin:
        print("Enter a valid pin")

    else:
        print("""
Choose your options
############################
SD - Show Details
SB - Show Balance
D  - Deposit 
W  - Withdraw
ST - Show Statement  
UP - Update PIN  
LT - Generate Last n statements 
LN - Apply for Loan                                   
E  - Exit""")
        
        user_input = input("Enter your choice:- ").upper() # this will convert lower to upper 
        if user_input == "SD": # sd will be converted to SD due to upper()
            bank_obj.show_details()
        elif user_input == "SB":
            bank_obj.show_balance()
        elif user_input == "D":
            user_amount = int(input("Enter the amount to be depositted :-"))
            bank_obj.deposit(user_amount)
        elif user_input == "W":
            user_amount = int(input("Enter the amount to be withdrawn:-"))
            bank_obj.withdraw(user_amount)
        elif user_input == "ST":
            bank_obj.show_statement()
        elif user_input == "UP":
            # bank_obj.update_pin(6785)
            # bank_obj.update_pin("sa89") # to check second validation of the update_pin() method
            bank_obj.update_pin(1234) 
        elif user_input == "LN":
            bank_obj.check_loan_eligibility(300000)
            # bank_obj.check_loan_eligibility(500000)
        elif user_input == "LT":
            bank_obj.last_few_statements(6)
        elif user_input == "E":
            print(f"Thank you for banking with {Bank.name}! Visit again!")
            
        else:
            # print("Invalid choice!")
            count += 1
            if count ==3:
                print("Too man failed attempts ! Try again after some time!")
                break
            print("Invalid choice!")
    
####    # TODO #### 
# generate account numer randomly using random library or 
# PIN shoudn't be alphanumeric or sequesce etc.
# implement loan
# last 5 staments

