# import random
# rock = 'r'
# scissor = 's'
# paper = 'p'
# emojis = {'rock':'👊','paper':'🖐','scissor':'✌'}
# choices = (tuple(emojis.keys()))

# def get_user_choice():
#     while True:
#          user_chioce = input("choose what you want?(r/p/s):").lower()
#          if user_chioce  in choices:
#             return user_chioce
#          else:
#             print("invalid choice")

# def display_choices(user_choice , computer_choice):
#     print(f'your choice{emojis[user_choice]}')
#     print(f'computer choice{emojis[computer_choice]}')

# def determine_winner(user_choice , computer_choice):
#     if(user_choice == computer_choice):
#         print('tie')

#     elif((user_choice=='paper' and computer_choice == 'rock')or
#      (user_choice=='rock'and computer_choice == 'scissor')or
#      (user_choice=='scissor'and computer_choice == 'paper')):
#         print('you win') 
#     else:
#         print('you loss')
            
            

# def play_game():
#     while True:
#         determine_winner(user_chioce , computer_choice)
#         user_chioce = get_user_choice()  

#         computer_choice = random.choice(choices)
#         display_choices(user_chioce , computer_choice)
  
#         should_continue = input("do you want to continue?(y/n):")
#         if(should_continue == 'n'):
#           print("okk!!!")
#           break

# play_game()    


import random

# Emojis for each choice
emojis = {'rock': '👊', 'paper': '🖐', 'scissor': '✌'}
choices = tuple(emojis.keys())  # ('rock', 'paper', 'scissor')

# Map short input to full choice
shortcuts = {'r': 'rock', 'p': 'paper', 's': 'scissor'}

def get_user_choice():
    while True:
        user_input = input("Choose what you want? (r/p/s): ").lower()
        if user_input in shortcuts:   # check shortcut
            return shortcuts[user_input]
        else:
            print("Invalid choice, please enter r/p/s")

def display_choices(user_choice, computer_choice):
    print(f"Your choice: {emojis[user_choice]}")
    print(f"Computer's choice: {emojis[computer_choice]}")

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        print("It's a tie!")
    elif ((user_choice == 'paper' and computer_choice == 'rock') or
          (user_choice == 'rock' and computer_choice == 'scissor') or
          (user_choice == 'scissor' and computer_choice == 'paper')):
        print("You win! 🎉")
    else:
        print("You lose 😢")

def play_game():
    while True:
        user_choice = get_user_choice()              # get input from user
        computer_choice = random.choice(choices)     # computer random pick
        display_choices(user_choice, computer_choice)
        determine_winner(user_choice, computer_choice)

        should_continue = input("Do you want to continue? (y/n): ").lower()
        if should_continue == 'n':
            print("Okay, thanks for playing! 👋")
            break

# Start the game
play_game()
