print(''' ---currency converter---
1.USD To INR
2.INR To USD
3.Exit ''')
while True:
    user_input = int(input('Enter the choice:'))
    if(user_input == 1):
        USD = float(input('enter the USD amount:'))
        INR = USD*85
        print(f'{USD}USD = {INR}INR')
    elif(user_input == 2):
        INR = float(input('enter the INR amount:'))
        USD = INR/85
        print(f'{INR}INR = {USD}USD')
    elif(user_input == 3):
        print('exiting ,bye🙏!!')
        break
    else:
        print('invalid choice!!')
        