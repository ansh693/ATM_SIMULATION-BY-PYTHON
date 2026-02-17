''' 
         ----  oop ----

class car :
    brand = 'unknown'
    color = 'unknown'
    year = 0
        
    def details(self):
        print('brand', self.brand)
        print('color' , self.color)
        print('year' , self.year)
        
car1 = car()
car2 = car()

car1.brand = 'found'
car1.color = 'red'
car1.year = 2024


car2.brand = 'byd'
car2.year = 'red'
car2.color = 2023

car1.details()
car2.details() '''


'''

          ----  init in oop ----


class student :
    def __init__(self , name , age , grade):
        self.name = name 
        self.age = age
        self.grade = grade
        
    def details(self):
        print('name:' , self.name)
        print('age :' , self.age)
        print('grade :' , self.grade)
        
student1 = student('ansh' , 19 , 'a')
student2 = student('raj' , 19 , 'a')

student1.details()
student2.details()'''



'''----  class method and static in oop ----'''

'''
class student :
    school_name = 'st school'
    
    def __init__(self , name , rollno):
        self.name = name 
        self.rollno = rollno
        
    def details(self):
        print(f'the name of student is {self.name} and roll no is {self.rollno} at {student.school_name}')
              
              
    @classmethod
    def change_school_name(cls ,new_name ):
        cls.school_name = new_name
        
    @staticmethod
    def greet():
        print('wlcome to my school')
    
    
student1 = student('ansh' , 18)
student2 = student('raj',52)
student3 = student('arvind' , 35)

student1.details()
student2.details()
student.change_school_name('fatima school ')
student.greet()
student3.details()
'''


'''
        ----  inheritance in python oop ----

class person :
    def __init__(self , name , age ):
        self.name = name
        self.age = age
        
    def introduce(self):
        print(f'hello my name is {self.name} and i am {self.age} years old')
        
class student(person):
    def __init__(self , name , age , rollno):
        super().__init__(name,age)
        self.rollno = rollno 
        
    def study(self):
        print(f'{self.name} is not studying hard ')
        
    def greet(self):
        print(f"{self.name} have to study hard ")
        
    def indentity(self):
        print(f'rollno : {self.rollno}')
        
student1 = student('ansh ' , 19 , 34435)
student1.introduce()
student1.study()
student1.greet()
student1.indentity()
    
student2 = student('raj ' , 19 , 36435)
student2.introduce()
student2.study()
student2.greet()
student2.indentity()''' 


'''class drive:
    def sound(self):
        print('this are the drive sound')
        
class car(drive):
    def sound(self):
        print('woooooooooooooooo 🚗') 
        
class bike(drive):
    def sound(self):
        print('brrrrrrrrrrrrrrr🏍')
        
my_car = car()
my_bike = bike()

my_car.sound()
my_bike.sound()'''



'''n = int(input())
for i in range(1 , n+1 , 2):
    space = ' ' *((n-i)//2)
    star = '*' * i
    print(space + star)'''
       
       
       
''' encapsulation in python oop ----'''
'''  
class bank:
    def __init__(self):
        self.__balance = 1000
        
    def show_balance(self):
        print(f'your balance is {self.__balance}')
        
    def deposit(self , amount):
        self.__balance += amount 
        print(f'you have deposited {amount}')
        
    def withdrawal(self , amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print(f'you have withdrawn {amount}')
        else:
            print('insufficient amount')
            
my_bank = bank()
my_bank.show_balance()
my_bank.deposit(5000)
my_bank.show_balance()
my_bank.withdrawal(2000)
my_bank.show_balance()


my_bank.__balance = 1000000
my_bank.show_balance() 

'''

''' muitiple inheritance in python oop ---- '''
'''
class device:
    def power_on(self):
        print('poer is on ')
        
class phone(device):
    def call(self):
        print('calling')
        
class smartphone(phone):
    def internet(self):
        print('browsing internet')
        
obj = smartphone()
obj.power_on()
obj.call()          
obj.internet()
'''


''' multilevel inheritance in python oop ---- '''
'''
class animal:
    def speak(self):
        print('animal  sound')
        
class dog( animal):
    def speak(self):
        super().speak()
        print('dog barks')
        
class cat(dog):
    def speak(slef):
        super().speak()
        print('cat meows')
        
odj = cat()
odj.speak()
'''



''' hierarchical inheritance in python oop ---- '''

'''
class vehicle:
    def __init__(self , brand):
        self.brand = brand 

class car(vehicle):
    def __init__(self , brand , model , year):
        super().__init__(brand)
        self.model = model 
        self.year = year
        
    def info(self):
        print(f'brand : {self.brand} , model : {self.model} , year : {self.year}')
        
class bike(vehicle):
    def __init__(self , brand , model ):
        super().__init__(brand)
        self.model = model 
        
    def info(self):
        print(f'brand : {self.brand} , model : {self.model}')
        
car1 = car('ford' , 'mustang' , 2024)
car2 = car('toyota' , 'corolla' , 2023)
car3 = car('honda' , 'civic' , 2022)
bike1 = bike('yamaha' , 'r15')
bike2 = bike('suzuki' , 'gixxer')

car1.info()
car2.info()
car3.info()
bike1.info()
bike2.info()
'''  

''' polymorphoism in python oop ---- '''

class animal:
    def __init__(self, sound):
        self.sound = sound

    def info(self):
        print('animal class')

class dog(animal):
    def __init__(self, breed , sound):
        super().__init__(sound)
        self.breed = breed
    def info(self):
        print(f'the dog is of breed {self.breed} and it makes {self.sound} sound')
        
class cat(animal):
    def __init__(self ,breed , sound ):
        super().__init__(sound)
        self.breed = breed
    def info(self):
        print(f'the cat is of breed {self.breed} and it makes {self.sound} sound')
        
class cow(animal):
    def __init__(self , breed , sound):
        super().__init__(sound)
        self.breed = breed
    def info(self):
        print(f'the cow is of breed {self.breed} and it makes {self.sound} sound')
        
animal = [dog('german','boww'),
          dog('chocho','boww'),
          cat('persian','meoww'),
          cat('siamese','meoww'),
          cow('holstein','moo'),
          cow('jersey','moo')]  
for a in animal:
    a.info()  




''' getter and setter in python oop ---- '''
'''
class student:
    def __init__(self , name  , marks ):
        self.__name = name
        self.__marks = marks
        
    def get_name(self):
        return self.__name
    
    def set_name(self , name):
        if name.strip()  != '':
            self.__name = name
        else :
            print('invalid name ')
            
    def get_marks(self):
        return self.__marks
    
    def set_marks(self , marks):
        if 0<= marks <= 100:
            self.__marks = marks 
        else:
            print('the must marks must in between 0 to 100 ')
            
            
    def show_info(self):
        print(f'student name is {self.__name} and marks is {self.__marks}')
        
        

student1 = student('ansh' , 95)
student2 = student('raj' , 85)  
student3 = student('arvind' , 75)       
student4 = student('akash' , 65)  

student1.show_info()
student2.show_info()                
student3.show_info()    
student4.show_info()

student1.set_name('anjali')

student1.show_info()
            '''
            
'''' polymorphism with method overriding in python oop ---- '''

'''
import math 
class shape:
    def area(self):
        pass
    
class circle(shape):
    def __init__(self , radius):
        self.radius = radius 
        
    def area (self):
        return math.pi * self.radius **2
    
class rectangle(shape):
    def __init__(self , length , width ):
        self.length = length
        self.width = width 
        
    def area(self):
        return self.length *self.width 
    
class triangle(shape):
    def __init__(self , base , height):
        self.base = base 
        self.height = height 
    def area(self):
        return 0.5*self.base *self.height
    
shapes = [circle(5), rectangle(4,6), triangle(3,8)]

for shape in shapes :
    print(f'area of {shape.__class__.__name__} is {shape.area():.2f}')
    
    
    
    '''
    
    
''' polymorphism with abstract class in python oop ---- '''
 
'''
from abc import ABC  , abstractmethod

class payment(ABC):
    @abstractmethod
    def make_payment(self , amount):
        pass 
     
class credit_card(payment):
    def __init__(self , card_number):
        self.card_number = card_number
        
    def make_payment(self , amount):
        print(f'payment of {amount} made using credit card {self.card_number[-4:]}')
        print('payment successful\n')

class upi(payment):
    def __init__(self , upi_id):
        self.upi_id  = upi_id  
    def make_payment(self , amount):
        print(f'processing your upi payment of rupees {amount} using upi id {self.upi_id[-4:]}')
        print('payment successfully done\n')
        
class net_banking(payment):
    def __init__(self , bank_name):
        self.bank_name = bank_name
    def make_payment(self, amount):
        print(f'processing your net banking payment of rupees {amount} using bank {self.bank_name}')
        print('payment done\n')
        
payments = [ 
            (credit_card('1234-4567-6789'),40000)
            ,(upi('ans@123') , 8005350) ,
            (net_banking('axis bank ') , 120000)
            ]

for method , amount in payments :
    method.make_payment(amount)
 '''



'''
class shape:
    def draw(self):
        print('i am drawing geometric shapes.')
        
class circle(shape):
    def draw(self):
        print('i am drawing circle . ')

class suqare(shape):
    def draw(self):
        print('i am draing suqare . ')

class rectangle(shape):
    def draw(self):
        print('i am drawing rectangle . ')
        
shapes = [circle()  , suqare() , rectangle()] 

for s in shapes:
    s.draw()       
'''
'''
class Employee:
    company_name = 'AG LTP'
    
    def __init__(self , name , salary ):
        self.name = name
        self.salary = salary 
        
    def get_info(self):
        print(f'the employe name is {self.name} and his salary is {self.salary} and he works at {Employee.company_name}')
        Employee.check_in(self.salary)
    @classmethod
    def change_company_name(cls , new_name):
        cls.company_name = new_name
        
    @staticmethod 
    def check_in(salary):
        if salary >= 50000:
            print('safe salary')
        else :
            print('not safe salary')
            
Employee1 = Employee('ansh ' , 20000)
Employee2 = Employee('raj' ,50000)
Employee3 = Employee('arvind' , 45000)

Employee1.get_info()
Employee2.get_info()
Employee.change_company_name('ansh enterprices')
                            
Employee3.get_info()
 '''
 
'''
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd

iris = load_iris()
x = pd.DataFrame(iris.data, columns=iris.feature_names)
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

pca = PCA(n_components=2, random_state=42)
x_pca = pca.fit_transform(x_scaled)
print("Explained variance ratio of 2 PCs:", pca.explained_variance_ratio_)
print("First 5 rows of transformed data:\n", x_pca[:5])'''

'''
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd

iris = load_iris()
x = pd.DataFrame(iris.data, columns=iris.feature_names)
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

pca = PCA(n_components=2, random_state=42)
x_pca = pca.fit_transform(x_scaled)
print("Explained variance ratio of 2 PCs:", pca.explained_variance_ratio_)
print("First 5 rows of transformed data:\n", x_pca[:5])
'''

    

        
   
    
        
    
 
 
 






        
        
        
    
