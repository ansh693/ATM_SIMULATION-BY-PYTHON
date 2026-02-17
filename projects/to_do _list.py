

tasks = []

while True:
    print(''' -----To Do List---  
    1. Add Task
    2. View Tasks 
    3. Delete Task
    4. Exit ''')
    user_input = int(input('Enter the choice by the no:'))

    if user_input == 1:
        task = input('Enter the task : ')
        tasks.append(task)
        print('task added!')
    elif user_input == 2:
        if len(tasks) == 0:
            print('No task have been added yet 😑😑!!')
        else:
            print('your Tasks😃!')
            for i, t in enumerate(tasks, start=1):
                print(f'{i}.{t}')




    elif user_input == 3:
        if len(tasks) == 0:
            print('No tasks to delete🙂!')
        else:
            print('your Tasks😃!')
            for i, t in enumerate(tasks, start=1):
                print(f'{i}.{t}')
            num = int(input("Enter the task number to delete: "))


    elif user_input == 4:
        print('exiting , okk!!')
        break
    else:
        print('invalid choice ,choose between 1-4')


    
