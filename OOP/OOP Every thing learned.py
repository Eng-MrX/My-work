# class Dog:
#     def __init__(self,name,breed,owner):
#         self.name=name
#         self.breed=breed
#         self.owner=owner
#     def bark(self):
#         print("Whoof whoof")
# class Owner:
#     def __init__(self,name,contact_info,address):
#         self.name=name
#         self.contact_info=contact_info
#         self.address=address
        

# Owner1=Owner("Mazen","010","Alex")
# dog1 =Dog("Max","German",Owner1)
# print(dog1.owner.name)
# class Person:
#     def __init__(self,name,age,interests):
#         self.name=name
#         self.age=age
#         self.interests=interests

#     def Greet(self):
#         print(f"Hello my name is {self.name} and I'm {self.age} years old and I love {self.interests}")

# person=Person("Mazen","18","Programming")
# person.Greet()

# class PC:
#     def __init__(self,model,realese,specs):
#         self.model=model
#         self.realese=realese
#         self.specs=specs
#     def intro(self):
#         print(f"This is the {self.model}\nit was realesed on the year {self.realese}\nIt has an {self.specs}")

# pc1=PC("Dell percision 7730",2015,"intel i5 8th gen\n16gb ramm DDR4\nAMD Readon Pro 4 gb\n512 Gb SSD and M.2")
# pc1.intro()
# class User:
#     def __init__(self,username,email,password):
#         self.username=username
#         self._email=email
#         self.password=password
#     @property
#     def email(self):
#         print("Email accessed")
#         return self._email
#     @email.setter
#     def email(self,new_email):
#         if "@" in self._email:
#             self._email=new_email
# sender=User("Mr.X","MrX@gmail.com",123)
# sender._email="sdfjksdf"
# print(sender.new_email)
# class BankAccount:
#     def __init__(self):
#         self._balance=0.0
#     @property
#     def balance(self):
#         return self._balance
#     def deposit(self,amount):
#         if amount >0:
#             self._balance+=amount
#         else:
#             raise ValueError("the deposit must be a positive number")
#     def withdraw(self,amount):
#         if amount>self._balance:
#             raise ValueError("Insuffcient funds")
#         if amount <= self._balance:
#             self._balance-=amount
# Account=BankAccount()
# print(Account.balance)
# Account.deposit(200.25)
# print(Account.balance)
# Account.withdraw(50.30)
# print(Account.balance)
class Vehicle:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def start(self):
        print(f"The {self.brand} {self.model} from {self.year} is starting","(",type(vehicle).__name__,")")
    def stop(self):
        print(f"The {self.brand} {self.model} from {self.year} is stopping","(",type(vehicle).__name__,")")
class Car(Vehicle):
    def __init__(self, brand, model, year,number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_doors=number_of_doors
class Motorcycle(Vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, model, year)
class Plane(Vehicle):
    def __init__(self, brand, model, year,number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_doors=number_of_doors
class Truck(Vehicle):
    def __init__(self, brand, model, year):
        super().__init__(brand, model, year)
vehicles=[
    Car("Ford","Mustang",2008,5),
    Motorcycle("Ninja","H2r",2012),
    Plane("Boeing",790,2009,16),
    Truck("Mercedes","Truck version",2000)
]
for vehicle in vehicles:
    vehicle.start()
    vehicle.stop()