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


class Bank:
    name = "HDFC Bank" # class level varaible 
    def __init__(self, acc_num, name, acc_type,atm_pin, bal = 5000): # initializer/consturctor 
        self.account_number= acc_num # TODO genertae account number randomly don't pass
        self.account_name = name           # instance variables
        self.account_type = acc_type
        self.balance = bal
        self.pin = atm_pin
        self.account_statement = []

    def show_details(self): # instance method
        print(f"""
Account Number:-{self.account_number}
Account Name:-{self.account_name}
Account_type:-{self.account_type}   # incase of tripple quotes, we can move it to the left most
Account Balance:-{self.balance}"""  # no issue of the indentation
 )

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
        for i in self.account_statement:
            print(i)
# print(self.account_statement) # o/p in list format
   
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

bank_obj = Bank(1234567, "Sanchita Jain", "Savings", 4568, 100000) # object instance

# bank_obj.show_details()
# bank_obj.show_balance()
# bank_obj.deposit(50000)
# bank_obj.withdraw(500000)

# lets treate this as atm
count = 0 # counter to introduce attempts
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
        elif user_input == "E":
            print(f"Thank you for banking with {Bank.name}! Visit again!")
            # break
# no    w this will work for invalid choices as well so do below 
        else:
            # print("Invalid choice!")
            count += 1
            if count ==3:
                print("Too man failed attempts ! Try again after some time!")
                break
            print("Invalid choice!")
# no    w we want to give user 3 attempts to make correct choice
    
####    # TODO #### 
# generate account numer randomly using random library or 
# PIN shoudn't be alphanumeric or sequesce etc.
# loan requirement 
# implement loan
# last 5 staments

