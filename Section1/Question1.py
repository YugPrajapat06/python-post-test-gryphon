class BankAccount : 
    __balance = 10000
    def deposit(self,amount):
        self.__balance = self.__balance + amount
        print("New Balance, After deposit : ",self.__balance)
        
    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient Balance")
        else:
            self.__balance = self.__balance - amount
            print("New Balance, After Withdraw : ",self.__balance)
    
    def getBalance(self):
        print("Current Balance : ",self.__balance)
        
        
# Create Object of BankAccount Class
ac1 = BankAccount()
ac2 = BankAccount()

ac1.deposit(2000) #call deposite method
ac1.withdraw(500) #call withdraw method
ac1.getBalance()

print("---------------------------")

ac2.deposit(3000) #call deposite method
ac2.withdraw(1000) #call withdraw method
ac2.getBalance()

