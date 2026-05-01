# 1
class Transport:
    def __init__(self, speed, fuel):
        self.speed = speed
        self.fuel = fuel

    def move(self):
        print(f"Transport {self.speed} tezlikda, {self.fuel}, yoqilgi bilan harakatlanmoqda")

class Car(Transport):
    def __init__(self, brand, speed, fuel, color):
        super().__init__(speed, fuel)
        self.brand = brand
        self.color = color

    def move(self):
        super().move()
        print(f"Car {self.brand}, rang: {self.color}")


c1 = Car("Mers", 200, 30, "Qora")
c1.move()

# 2
class Person:
    def __init__(self, name, age, gander):
        self.name = name
        self.age = age
        self.gander = gander

    def introduce(self):
        print(f"ismi: {self.name}, yoshi: {self.age}, jinsi: {self.gander}")

class Student(Person):
    def __init__(self, name, age, gander, grade, university):
        super().__init__(name, age, gander)
        self.grade = grade
        self.university = university

    def introduce(self):
        super().introduce()
        print(f"kursi: {self.grade}, universiteti: {self.university}")

s1 = Student("Jamshid", 16, "Erkak", 1, "TATU")
s1.introduce()

# 3
class Animal:
    def __init__(self, name, age, type):
        self.name = name
        self.age = age
        self.type = type

    def eat(self):
        print(f"{self.name}, ovqat yeyapti")

class Dog(Animal):
    def __init__(self, name, age, type, breed, color):
        super().__init__(name, age, type)
        self.breed = breed
        self.color = color

    def eat(self):
        super().eat()
        print(f"{self.name}, Tez yeyapti!")

d1 = Dog("Jamshid", 16, "sudralib yuruvchi", "Qiz", 12)
d1.eat()

# 5
class Shape:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def area(self):
        print(f"Shakl yuzasi aniqlanmagan")

class Rectangle(Shape):
    def __init__(self, name, color, width, height):
        super().__init__(name, color)
        self.width = width
        self.height = height

    def area(self):
        print(f"{super()}")
        print(f"yuzasi: {self.width}")

r1 = Rectangle("Jamshid", 2, "2,5", 3)
r1.area()

# 6
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"{self.title}, oqilmoqda")

class EBook(Book):
    def __init__(self, title, author, pages, file_size, format):
        super().__init__(title, author, pages)
        self.file_size = file_size
        self.format = format

    def read(self):
        print(f"Format: {self.format}, file size: {self.file_size}")

e1 = EBook("Kdhwi", "A.Qodiriy", "Otkan kunlar", "kjd", "1080p")
e1.read()

# 7
class Device:
    def __init__(self, brand, power, warranty):
        self.brand = brand
        self.power = power
        self.warranty = warranty

    def turn_on(self):
        print(f"{self.brand} yoqildi")


class Phone(Device):
    def __init__(self, brand, power, warranty, model, sim_count):
        super().__init__(brand, power, warranty)
        self.model = model
        self.sim_count = sim_count

    def turn_on(self):
        super().turn_on()
        print(f"{self.model} va {self.sim_count} ta SIM karta bilan yoqildi")

    def call(self):
        print(f"{self.model} orqali qo'ng'iroq qilindi")

p1 = Phone("Samsung", 256, 200, "S26 ultra", "Beline")
p1.call()

# 8
class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def login(self):
        print(f"{self.username} tizimga kirdi")


class Admin(User):
    def __init__(self, username, password, email, role, permissions):
        super().__init__(username, password, email)
        self.role = role
        self.permissions = permissions

    def login(self):
        super().login()
        print(f"Role: {self.role} | Permissions: {self.permissions}")
        print("Admin paneliga muvaffaqiyatli kirildi")

    def delete_user(self, username):
        print(f"Foydalanuvchi {username} o'chirildi")

a1 = Admin("jemfur.", "AAE6725", "jemfur696@", "wk", "skjf")
a1.login()

# 9
class Vehicle:
    def __init__(self, speed, weight, fuel_type):
        self.speed = speed
        self.weight = weight
        self.fuel_type = fuel_type

    def drive(self):
        print("tezlik bilan harakat")


class Bike(Vehicle):
    def __init__(self, speed, weight, fuel_type, bike_type, gear):
        super().__init__(speed, weight, fuel_type)
        self.bike_type = bike_type
        self.gear = gear

    def drive(self):
        super().drive()
        print("bike_type chaqiradi")
        print("gear chaqiradi")


bike1 = Bike(40, 15, "benzin", "mountain", 21)
bike1.drive()

# 10
class Teacher:
    def __init__(self, name, subject, experience):
        self.name = name
        self.subject = subject
        self.experience = experience

    def teach(self):
        print(f"{self.name} dars bermoqda")


class MathTeacher(Teacher):
    def __init__(self, name, subject, experience, level, salary):
        super().__init__(name, subject, experience)
        self.level = level
        self.salary = salary

    def teach(self):
        super().teach()
        print("level haqida chiqaradi")
        print("solve_problem → masala yechadi")


mt = MathTeacher("Azizov", "Matematika", 8, "Senior", 15000000)
mt.teach()
