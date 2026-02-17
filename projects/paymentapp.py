from abc import ABC , abstractmethod

class payementapp(ABC):
    @abstractmethod
    def pay(self , amount):
        pass
    
class creditcard(payementapp):
    def __init__(self , cardnumber , cvv , expirydate):
        self.cardnumber = cardnumber
        self.cvv = cvv 
        self.expirydate = expirydate  
    def pay(self, amount):
        print(f'processing credit card payment of {self.cardnumber[-4:]}')
        print(f' cvv : {self.cvv[-3:]}')
        print(f' card expiry date : {self.expirydate}')
        print(f'the amount of {amount} has been debited from your credit card')
        print('successfully paid using credit card')
        
class upi(payementapp):
    def __init__(self , upiid , password):
        self.upiid = upiid
        self.password = password
    def pay (self , amount):
        print(f'processing UPI payment using {self.upiid}')
        print(f'the amount of {amount} has been debited from your UPI account')
        print('successfully paid using UPI')
        
class netbanking(payementapp):
    def __init__(self , bankname , username ):
        self.bankname = bankname
        self.username = username
    def pay(self ,amount):
        print(f"\n🏦 Processing Net Banking Payment...")
        print(f"Bank: {self.bankname}")
        # show last 4 chars of username (or whole username if short)
        print(f"User ending with: {self.username[-4:] if len(self.username) >= 4 else self.username}")
        print(f"Amount: ₹{amount:.2f}")
        print("✅ Net Banking Payment Successful!")
def main():
    while True:
        print('---Welcome to securepay ---')
        print('select the payment ')
        print('1. credit card')
        print('2. upi')
        print('3. netbanking ')
        print('4. Exit')
        
        choice = input('enter the choice(1/2/3/4): ')
        
        if choice == '1':
            card_number = input("Enter card number: ")
            cvv = input('enter the cvv :')
            expirydate = input('enter the expirydate :')
            payment_method = creditcard(card_number, cvv , expirydate)
        
        elif choice == '2':
            upiid = input('enter the upi id  :')
            password = input('enter the password :')
            payment_method = upi(upiid , password)
            
        elif choice == '3' :
            bankname = input('enter the bank name :')
            username = input('enter the username :')
            payment_method = netbanking(bankname, username)
        
        elif choice == '4' :
            print('ok thank you for our service ')
            break
        
        else :
            print('invalid choice ')
            continue
        
        amount = float(input('Enter the payment amount :'))
        payment_method.pay(amount)
        
if __name__ == '__main__':
    main()
    
    
    
        
            
 

    
