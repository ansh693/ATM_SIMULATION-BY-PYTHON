

from datetime import datetime
from tabulate import tabulate




expenses = []  # to store our expense records
categories = ['food', 'travel', 'shopping', 'bill', 'other']


def show_menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print('3. Delect Expenes')
    print("4. Exit")


def show_category():
    print('\nselect the category:')
    for i , cat in enumerate(categories,start=1):
        print(f'{i}:{cat}')
    while True:
            choice = input("Enter category number: ")
            if choice.isdigit() and 1 <= int(choice) <= len(categories):
                return categories[int(choice) - 1]
            else:
                print("❌ Invalid choice. Please select a valid number.")

while True :
     show_menu()
     choice = input('enter your choice :')
    
     if choice == '1':
          desc = input('enter the descriction :')
          try :
               amount = float(input('enter the amount :'))
               choosen_category = show_category()
               expenses.append((desc , amount , choosen_category))
               print(f'✅Added [{choosen_category}] - ${amount} ({desc})')
          except ValueError :
               print('invalid amount , pls enter number . ')

     elif choice == '2':
          if not expenses:
               print('No expens entry yet .  ')
          else :
               print('\n---your expenses---')
               for i ,(desc , amount , cat) in enumerate(expenses , start=1):
                    print(f'{i}. [{cat[0]}] - ${amount} ({desc})')
                     
     elif choice == '3' : 
          if len(expenses) == 0:
            print('No tasks to delete🙂!')
          else:
            print('your Tasks😃!')
            for i, t in enumerate(expenses, start=1):
                print(f'{i}.{t}')
            num = int(input("Enter the expens number to delete: "))
            if 1 <= num <= len(expenses):
                removed = expenses.pop(num - 1)
                print(f"Deleted expense: [{removed[0]}] - ${removed[1]} ({removed[1]})")
            else:
                print("❌ Invalid expense number.")

     elif choice == '4':
         print('okk !! , byee ')
         break
     else:
         print('invalid choice , pls try again .')






       
          


    

     