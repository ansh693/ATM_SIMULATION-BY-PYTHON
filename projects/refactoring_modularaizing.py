
import random
emojis = {'r':'👊','p':'🖐','s':'✌'}
choices =('r','p','s')

def get_user_chioce():
    while True:
         user_chioce = input("choose what you want?(r/p/s):").lower()
         if user_chioce  in choices:
            return user_chioce
         else:
            print("invalid choice")

def display_choices(user_chioce , computer_choice):
    print(f'your choice{emojis[user_chioce]}')
    print(f'computer choice{emojis[computer_choice]}')

def determine_winner(user_chioce , computer_choice):
    if(user_chioce == computer_choice):
        print('tie')

    elif((user_chioce=='p' and computer_choice == 'r')or
     (user_chioce=='r'and computer_choice == 's')or
     (user_chioce=='s'and computer_choice == 'p')):
        print('you win') 
    else:
        print('you loss')
            
            

def play_game():
    while True:
        determine_winner(user_chioce , computer_choice)
        user_chioce = get_user_chioce()  

        computer_choice = random.choice(choices)
        display_choices(user_chioce , computer_choice)
  
        should_continue = input("do you want to continue?(y/n):")
        if(should_continue == 'n'):
          print("okk!!!")
          break
play_game()    