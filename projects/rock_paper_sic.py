
import random
emojis = {'r':'👊','p':'🖐','s':'✌'}
choices =('r','p','s')

while True:  
    user_chioce = input("choose what you want?(r/p/s):").lower()
    if user_chioce not in choices:
        print("invalid choice")
        continue

    computer_choice = random.choice(choices)

    print(f'your choice{emojis[user_chioce]}')
    print(f'computer choice{emojis[computer_choice]}')

    if(user_chioce == computer_choice):
        print('tie')

    elif((user_chioce=='p' and computer_choice == 'r')or
     (user_chioce=='r'and computer_choice == 's')or
     (user_chioce=='s'and computer_choice == 'p')):
        print('you win') 
    else:
        print('you loss')
  
    should_continue = input("do you want to continue?(y/n):")
    if(should_continue == 'n'):
        print("ok!!!")
        break
    