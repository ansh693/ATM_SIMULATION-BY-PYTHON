class student :
    def __init__(self , name , marks):
        self.name = name 
        self.marks = marks 
        
    def get_info (self):
        print(f'student name : {self.name} and mrks : {self.marks}')
        
    def save_to_file(self):
        with open('student.txt' , 'a') as file:
            file.write('{self.name}-{self.marks}\n')
            