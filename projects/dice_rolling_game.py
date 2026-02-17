
import random

choose = input("roll the dice? (y/n):")
if choose == 'y':
    num_dice = int(input("how many dice do you want?(1/2):"))
    if num_dice == 1:
        dies1 = random.randint(1,6)
        print(f"{dies1}")
    elif num_dice == 2:
        dies1 = random.randint(1,6)
        dies2 = random.randint(1,6)
        print(f"({dies1},{dies2})")
    else:
        print("invalid number of dice")
elif choose == 'n':
    print("thanks for playing")
else:
    print("invalid choice")