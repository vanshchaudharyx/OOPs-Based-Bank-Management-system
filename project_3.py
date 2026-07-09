#Bank Management system by using only oops concept.
from abc import ABC ,abstractmethod
#Abstract class import
class BankAccount(ABC): #Abstract class
    def __init__(self,name,balance): #Constructor
        self.name=name #Username
        self.__balance=balance #Encapsulation private variable
    def deposit(self,amount):
        self.__balance+=amount
        print("Rs",amount,"Successfully Deposited")
    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance-=amount
            print("Remaining Balance:",self.__balance)
            
            print("Rs",amount,"Amount Deducted")
        else:
            print("Insuffucent Amount")
    def check_balance(self):
        #Balance Checking method
        print("Current Balance in your account = Rs",self.__balance)
    @abstractmethod
    def account_type(self):
        #Abstract method
        #Abstraction
        ...
class SavingAccount(BankAccount):
    #Child class of BankAccount
    #Inheritence
    #Overriding
    #Polymorhism
    def account_type(self):
        print("\n Saving Account")
class CurrenAcount(BankAccount):
    #Child class of BankAccount
    #Inheritence
    #Overriding
    #Polymorphism
    def account_type(self):
        print("\n Current Account")
        

print("==============BANK MANAGEMENT SYSTEM==============")
name=input("Enter your name:")
balance=float(input("Enter the balance:"))
print("1. \n Saving Account")
print("2. \n Current Account")

choice=int(input("Select your account type:"))

if choice==1:
    account=SavingAccount(name,balance)
    #Saving Account
elif choice==2:
    account=CurrenAcount(name,balance)
    #Current Account
else:
    print("Invalid Choice")
    exit()
while(True):
    #infinite loop
    print("=======MENU=======")
    print("1.\nDEPOSIT")
    print("2.\nWITHDRAW")
    print("3.\nCHECKBALANCE")
    print("4.\nACCOUNT TYPE")
    print("5.\nEXIT")
    
    option=int(input("Enter your choice:"))
    if option ==1:
        amount=float(input("Enter your deposit amount:"))
        account.deposit(amount)
    elif option ==2:
        amount=float(input("Enter withdraw amount:"))
        account.withdraw(amount)
    elif option ==3:
        account.check_balance()
    elif option==4:
        account.account_type()
    elif option ==5:
        print("Thank You For Using My ATM")
        break
    else:
        print("Invalid Choice")
   



        
                
        
