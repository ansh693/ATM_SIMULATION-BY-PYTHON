class Student:
    def __init__(self , name  , marks ):
        self.name = name
        self.marks = marks 
        
    def get_info(self):
        print(f'name : {self.name} and marks : {self.marks}')
    def save_to_file(self):
        with open('student.txt' ,'a') as file :
            file.write(f'{self.name}-{self.marks}\n')