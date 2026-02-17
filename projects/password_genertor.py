import random 
import string
def generate_password(length=12):
    character = string.ascii_letters+string.digits+string.punctuation
    password = ''.join(random.choice(character) for _ in range(length))
    return password  
try :
    user_length = int(input("enter password length:"))
    if user_length<4:
        print("password length should be at least 4")
    else:
        print("your generated passord is :",generate_password(user_length))
except ValueError:
    print("please enter a valid number")