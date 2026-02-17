class account :
    def __init__(self , name , bal=0 ):
        self.name = name 
        self.bal = bal
        
    def desposit(self , amount):
        self.bal += amount
        print(f'the amount {amount} is deposited balance amount is {self.bal}')
        
    def withdrawn(self , amount):
        if amount > self.bal :
            print('insufficinet balance')
        else:
            self.bal -= amount
            print(f'the amount {amount} has been withdrawn ')
            
    def show_bal(self):
        print('the  balance amount is :' , self.bal)
        
    def account_type(self):
        print('this is a current account')
        
class saving_account(account):
    def __init__(self , name , bal=0):
        super().__init__(name , bal)
        
    def account_type(self):
        print('this is saving account')
        
a1 = saving_account('ansh' , 1000  )
a1.show_bal()
a2 = account('sheela ' , 5000000)
a2.show_bal()

        
    