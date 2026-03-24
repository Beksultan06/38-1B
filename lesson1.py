


#class User:  # чертеж 
        # __init__ - конструтор для создание атрибутов 
#     def __init__(self, username, age):
#         self.username = username
#         self.age = age
# 
#     def hello(self):
#         return f"{self.username}, {self.age}"
# 
# user1 = User("Bob", "15") # экземпляр класса
# 
# print(user1.username)
# print(user1.age)
# 
# print(user1.hello())

# user2 = User() # экземпляр класса
# user3 = User() # экземпляр класса



class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def drive(self):
        print(f"{self.brand}, едет со скоростью {self.speed}")

bmw = Car("M5", 80)
bmw.drive()