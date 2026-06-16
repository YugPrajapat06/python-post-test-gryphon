from abc import ABC, abstractmethod

class Payment:
    @abstractmethod
    def pay(self):
        pass
    
    @abstractmethod
    def receipt(self):
        pass
    
class Gpay(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Gpay") 
    def receipt(self):
        print("This is your Gpay Receipt")
        
class CreditCard(Payment):
    def pay(self, amount):
        print(f"Paid {amount} using Credit Card") 
    def receipt(self):
        print("This is your Credit Card Receipt")
        
gpay_user = Gpay() #Create Object of GPay Class

gpay_user.pay(1000) #call pay method
gpay_user.receipt() #call receipt method

print("---------------------------")

cc_user = CreditCard() #Create Object of CreditCard Class

cc_user.pay(2000) #call pay method
cc_user.receipt() #call receipt method