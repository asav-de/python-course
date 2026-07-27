# class Person:
#     count = 0
#
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Person.count += 1
#
#     @classmethod
#     def from_string(cls, data):  # альтернативний конструктор
#         name, age = data.split('-')
#         return cls(name, int(age))
#
#     @classmethod
#     def get_count(cls):
#         return cls.count
# p1 = Person.from_string('Олена-20')
# print(p1.name, p1.age)  # Олена 20
# print(Person.get_count())  # 1




# s2 = Student('Oleh',21,[3,4])
#
#
# print(Student.name)
#
# print(s2.name)

# print(s1.get_average_sccre())
# print(s1.get_scores_less_value(4))

# #============== Основи класів ======
# Створіть клас Book з полями title, author, year. Створіть 3 об'єкти різних книг.
# Створіть клас Phone з полями brand, model, price. Виведіть інформацію про кожен телефон.
# Створіть клас Circle з полем radius та методом area(), який повертає площу кола.
# Створіть клас Rectangle з полями width, height та методами area() і perimeter().
# Створіть клас Student з полями name, grades (список). Додайте метод average(), який повертає середній бал.
# Створіть клас BankAccount з полем balance та методами deposit(amount) і withdraw(amount).
# Створіть клас Car з полями brand, speed. Додайте методи accelerate(value) та brake(value), які змінюють швидкість.
# #============== Конструктор __init__ ======
# Створіть клас Person з конструктором, що приймає name та age. Створіть 3 об'єкти.
# Створіть клас Car з конструктором (brand, model, year, price). Виведіть інформацію про авто.
# Створіть клас Triangle з конструктором (a, b, c). Додайте метод perimeter() та is_valid().
# Створіть клас BankAccount з конструктором (owner, balance=0). Додайте методи deposit() і withdraw() з перевіркою.
# Створіть клас Temperature з конструктором (celsius). Додайте метод to_fahrenheit().
# Створіть клас Playlist з конструктором (name, songs=[]). Додайте методи add_song() та show().
# Створіть клас Matrix з конструктором, що приймає двовимірний список. Додайте метод display().
# #============== Методи ======
# Створіть клас Calculator з методами add(), subtract(), multiply(), divide(). Кожен метод приймає два числа.
# Створіть клас StringProcessor з методами: upper(), lower(), reverse(), count_words() для обробки рядка.
# Створіть клас TodoList з полем tasks (список) та методами add_task(), remove_task(), show_tasks().
# Створіть клас Counter з полем count та методами increment(), decrement(), reset(), get_value().
# Створіть клас Password з методами generate(length), check_strength(), та is_valid().
# Створіть клас Converter з методами: km_to_miles(), celsius_to_fahrenheit(), kg_to_pounds().
# #============== Інкапсуляція та властивості ======
# class Test:
#     def __init__(self):
#         self.a = 11
#         self._p = 90
#         self.__b = 2277
#     def get_b(self):
#         return self.__b
#
# # -----
# t1 = Test()
# print(t1.a)
# print(t1._p)
# print(t1._Test__b)
# print(t1.get_b())
# -----
# class MyClass:
#     def __init__(self, a,b):
#         self.a = a
#         self.b = b
#     @property
#     def sum(self):
#         return self.a + self.b
#     @property
#     def product(self):
#         return self.a * self.b
# # ---
# m1 = MyClass(2,7)
# print(m1.sum)
# print(m1.product)
# ----
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     @property
#     def area(self):
#         return self.width * self.height
#     @property
#     def perimeter(self):
#         return 2 * self.width + 2 * self.height
# #     ----
# r1 = Rectangle(10, 20)
# print(r1.area)
# print(r1.perimeter)
# -------------------
# class Rectangle:
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
#     # ----- width
#     @property
#     def width(self):
#         return self.__width
#     @width.setter
#     def width(self, value):
#         if value < 0:
#             raise Exception('Value is negative!')
#         self.__width = value
#     # ---- height
#     @property
#     def height(self):
#         return self.__height
#     @height.setter
#     def height(self, value):
#         if value < 0:
#             raise Exception('Value is negative!')
#         self.__height = value
#     # -----
#     @property
#     def area(self):
#         return self.width * self.height
#
#     @property
#     def perimeter(self):
#         return 2 * self.width + 2 * self.height
# #     ----
# r1 = Rectangle(10, 20)
# print(r1.area)
# print(r1.perimeter)
# Створіть клас User з приватним полем __password. Додайте методи set_password() та check_password().
# Створіть клас Temperature з @property для celsius, fahrenheit. Зміна одного автоматично змінює інше.
# Створіть клас Product з @property для price, що не дозволяє від'ємні значення.
# class Product:
#     def __init__(self, title, price):
#         self.title = title
#         self.price = price
#     #     ---- price
#     @property
#     def price(self):
#         return self.__price
#     @price.setter
#     def price(self, new_price):
#         if new_price<0:
#             raise Exception('Negative price!!!')
#         self.__price = new_price
# # ----
# pr1 = Product('Tea', 12)
# pr1.price = -100
# print(pr1.title)
# Створіть клас Person з приватним __age та @property, що перевіряє діапазон 0–150.
# Створіть клас Rectangle з @property для area (тільки getter, обчислюване).
# Створіть клас Email з @property для address, що перевіряє наявність "@" та ".".
# #============== Статичні поля та методи ======
# class Test:
#     def __init__(self, owner):
#         self.owner = owner
#     @staticmethod
#     def say_hi(user_name):
#         print("hi " + user_name )
#
#     def say_hi2(self, user_name):
#         print(f"hi {user_name} from {self.owner}")
# # ----
# Test.say_hi("Ivan")
# # ----
# t1 = Test("Oleh")
# t1.say_hi2("Ivan")
# ---------------

# Створіть клас Employee з статичним полем company_name та лічильником створених об'єктів.
# class Employee:
#     company_name ='Noname'
#     obj_number = 0
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         Employee.obj_number += 1
#     def __del__(self):
#         print('----del ----')
#         Employee.obj_number -= 1
# # -----
# e1 = Employee('John',20)
# e2 = Employee('Ivan',30)
# e3 = Employee('Ivan1',30)
#
# del e2
# print('============')
# print(Employee.company_name)
# print(e1.obj_number)

# Створіть клас MathUtils з @staticmethod методами: factorial(), is_prime(), gcd().
# Створіть клас Date з @classmethod from_string(), що створює дату з рядка "дд-мм-рррр".
# Створіть клас Config з статичними полями (debug, version) та @classmethod для їх зміни.
# class Options:
#     debug = True
#     version = '0.0.1'
#     @classmethod
#     def reset(cls):
#         cls.debug = False
#         cls.version = '0.0.1'
# # ------
# Options.debug = False
# Options.version = '0.0.45'
# print(f'{Options.debug}, {Options.version}')
# Options.reset()
# print(f'{Options.debug}, {Options.version}')

# Створіть клас Validator з @staticmethod методами: is_email(), is_phone(), is_password_strong().
# Створіть клас Logger з @classmethod, що зберігає та виводить повідомлення з часовою міткою.
# #============== Магічні методи ======
# class Employee:
#     company_name ='Noname'
#     obj_number = 0
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#         Employee.obj_number += 1
#     def __del__(self):
#         print('----del ----')
#         Employee.obj_number -= 1
#     def __int__(self):
#         return self.age
#     def __str__(self):
#         return f'{self.name} : {self.age}'
#     def __repr__(self):
#         return f'Employee {self.name}, age {self.age}'
#     def __add__(self,other):
#         return Employee(self.name,self.age+other)
#     def __radd__(self,other):
#         return self + other
#     def __eq__(self,other):
#         if type(other) == Employee:
#             return self.name == other.name
#         return self.age == other
#     def __getitem__(self,key):
#         match key:
#             case 'name' | 0:
#                 return self.name
#             case 'age' | 1:
#                 return self.age
#     def __setitem__(self, key, value):
#         match key:
#             case 'name' | 0:
#                 self.name = value
#             case 'age' | 1:
#                 self.age = value
# # ------------
# e1 = Employee('John',65)
# e2 = Employee('John',15)
# # print(e1['name'])
# # e1['age'] = 900
# # print(e1[1])
# for i in range(2):
#     print(e1[i])

#
# e3 = e1 + e2
# e2 = e1 + 10
# print(e2)
# e3 = 5 + e1
# print(e3)
# if e1 == 65:
#     print('Pendioner!')
# if e1 == e2:
#     print('equal ages')
# ----------
from random import randint
from typing import TypeVar
from unittest import case

# ===================
# class RandInDec:
#     def __getitem__(self, key):
#         match key:
#             case 1: return randint(1, 10)
#             case 2: return randint(11, 20)
#             case 3: return randint(21, 30)
# # -----
# rn = RandInDec()
# for i in range(1,4):
#     print(rn[i])

# Додайте __str__ та __repr__ до класу Person(name, age). Перевірте через print() та repr().
# Створіть клас Money(amount, currency) з перевантаженням +, -, == (тільки однакова валюта).
# Створіть клас Fraction(numerator, denominator) з перевантаженням +, -, *, /, ==, str().
# Створіть клас Matrix з перевантаженням + та * для матриць.
# Створіть клас ShoppingCart з __len__ (кількість товарів), __contains__ (перевірка товару), __str__.
# Створіть клас Temperature з __add__, __sub__, __gt__, __lt__, __eq__, __str__.
# Створіть клас Color(r, g, b) з __add__ (змішування кольорів), __eq__, __str__.
# ========= індексатори ==========
# class StudentGrades:
#     def __init__(self):
#         self.grades = {}
#
#     def __getitem__(self, subject):
#         return self.grades[subject]
#     def __setitem__(self, subject, grade):
#         self.grades[subject] = grade
#     def __delitem__(self, subject):
#         del self.grades[subject]
# # --------
# student = StudentGrades()
# student["Math"] = 95
# student["Python"] = 100
# print(student["Math"])
# del student["Math"]
# -------
# Створити клас Notebook, який зберігає нотатки у списку та дозволяє отримувати, змінювати і видаляти нотатки через індекс.
# Створити клас StudentGrades, який зберігає оцінки студента з предметів та дозволяє працювати з ними через назву предмета.
# Створити клас PhoneBook, який зберігає номери телефонів і дозволяє отримувати, змінювати та видаляти номер за іменем людини.
# Створити клас ShoppingCart, який зберігає товари та їх кількість і дозволяє працювати з товарами через їхню назву.
# Створити клас WeekSchedule, який зберігає розклад занять на тиждень і дозволяє звертатися до подій через назву дня.
# Створити клас Library, який зберігає книги за каталоговими номерами і дозволяє отримувати, змінювати та видаляти книгу за номером.
# Створити клас TemperatureArchive, який зберігає температуру за датами і дозволяє працювати з даними через дату.
# Створити клас Playlist, який зберігає список пісень і дозволяє отримувати, змінювати та видаляти пісні за індексом.
# Створити клас Settings, який зберігає налаштування програми та дозволяє працювати з ними через назву налаштування.
# Створити клас Inventory, який зберігає кількість товарів на складі та дозволяє отримувати, змінювати і видаляти дані через назву товару.

# #============== Ітератори ======
# =====================
# class Vector:
#     def __init__(self, x, y, z):
#         self.x = x
#         self.y = y
#         self.z = z
#         self.num = 0
#     def __str__(self):
#         return f"({self.x}, {self.y}, {self.z})"
#     def __iter__(self):
#         # return self
#         return iter([self.x, self.y, self.z])
#     # def __next__(self):
#     #     if self.num == 3:
#     #         self.num = 0
#     #         raise StopIteration
#     #     value = 0
#     #     match self.num:
#     #         case 0:
#     #             value = self.x
#     #         case 1:
#     #             value =  self.y
#     #         case 2:
#     #             value =  self.z
#     #     self.num += 1
#     #     return value
# # ----
# v = Vector(1, 2, 3)
# for x in v:
#     print(x)
# Створіть ітератор Range, що працює як range(start, stop, step) з підтримкою циклу for.
# Створіть ітератор Fibonacci, що повертає числа Фібоначчі до заданої кількості.
# Створіть клас Playlist з __iter__, що дозволяє перебирати пісні у циклі for.
# Створіть ітератор PowersOfTwo, що повертає степені двійки від 2⁰ до 2ⁿ.
# Створіть клас FileReader з __iter__, що читає файл рядок за рядком.
# Створіть ітератор InfiniteCounter, що рахує від start нескінченно. Використайте з break.
# ======приклад звертання до поля, назва якого у окремій дзмінній===================
# class Person:
#     def __init__(self, name: str, age: int) -> None:
#         self.name = name
#         self.age = age
#
# # ------
# p = Person("John", 19)
# f_name ='address'
# print(hasattr(p, f_name))
# setattr(p, f_name,'My address')
# # p[f_name] = 'My address'
# print(hasattr(p, f_name))
# print(getattr(p, f_name))
# =========================
# class Person:
#     def __init__(self, name: str, age: int) -> None:
#         self.name = name
#         self.age = age
#     def __str__(self) -> str:
#         return f'{self.name} is {self.age} years old'
#     def say_hallo(self):
#         print(f'Hello from {self.name}!')
#
# # -----
# class Student(Person):
#     def __init__(self, name: str, age: int, course:int, scores: list[int]) -> None:
#         super().__init__(name, age)
#         self.course = course
#         self.scores = scores
#     def get_average(self) -> int:
#         return sum(self.scores) / len(self.scores)
#     def __str__(self) -> str:
#         return f'{super().__str__()}   Average Score = {self.get_average()}'
# # -----------
# s1 = Student('John', 10, 2, [1, 2, 3])
# s1.print_super()
# print(Student.mro())



# #============== Наслідування ======
# Створіть клас Animal з методом speak(). На основі нього — Cat, Dog, Bird з перевизначеним speak().
# Створіть клас Figure з методом area(). Створіть Rect, Circle, Triangle з обчисленням площі.
# ----
#       Задача 1. Створити клас Dice, який представляє гральний кубик (одне поле faceCount -
#       кліькістьграней) і дозволяє генерувати випадкове число від 1 до кількості граней.
# --
# from random import randint
# class Dice:
#     def __init__(self, faceCount=6):
#         self.faceCount = faceCount
#     def get_random_score(self) -> int:
#         return randint(1, self.faceCount)
#     def __str__(self):
#         return f'Dice: {self.faceCount}'
# # -----
# #       Потім на основі цього класу створити клас , який дозволяє вказати не тільки кількість граней,
# #       а й кількість спроб - attemptCount (при цьому як випадкове число повертається середнє значення).
# # ----
# class MultiDice(Dice):
#     def __init__(self, faceCount=6, attemptCount=1):
#         super().__init__(faceCount)
#         self.attemptCount = attemptCount
#     def get_random_score(self) -> int:
#         return sum( [super().get_random_score() for _ in range(self.attemptCount)] )/self.attemptCount
#     def __str__(self):
#         return f'{super().__str__()}, attempts: {self.attemptCount}'
# # ----- Converter to percentage
# class MultiMultiPercentageDice(MultiDice):
#     def __init__(self, convert_to_percentage=False, faceCount=6, attemptCount=1):
#         super().__init__(faceCount, attemptCount)
#         self.convert_to_percentage = convert_to_percentage
#     def get_random_score(self) -> int:
#         score = super().get_random_score()
#         if self.convert_to_percentage:
#             return  score*100//6
#         return score
# # ----
# md = MultiMultiPercentageDice(True)
# print(md)
# print(md.get_random_score())
# ===============
#       //         Задача . Реалізувати класи TTime (“години.хвилини”) та TMoney (“гривні.копійки”), які містять методи збільшення/зменшення величин на 1 та додавання двох величин. Згенерувати поступово випадковим чином   пар (час, гроші), де час – тривалість виконання роботи, а гроші – вартість однієї хвилини роботи працівників. Обчислити витрати на виконання кожної із робіт.
#       // Як бачимо, у обох класах є два поля, для кожного з яких можна задати мінімальне та мксимальне значення.. Тому, щоб не дублювати код можна описати спільного предка - клас TPair, який представляє пару чисел і містить методи для їх збільшення/зменшення  на 1 та додавання двох величин.
#       //       Pair
#       // --- властивості ---
#       // number1 (більше - години)
#       // number2 (менше - хвилини)
#       // --- методи ----
#       // increase
#       // decrease
#       // add
# import math
# class Pair:
#     def __init__(self, number1, number2, min_1, max_1, min_2, max_2, separator = '-'):
#         self.number1 = number1
#         self.number2 = number2
#         self.min_1 = min_1
#         self.max_1 = max_1
#         self.min_2 = min_2
#         self.max_2 = max_2
#         self.separator = separator
#     def increase(self):
#         self.number2 += 1
#         if self.number2 > self.max_2:
#             self.number1+=1
#             if self.number1 > self.max_1:
#                 self.number1 = self.min_1
#             self.number2 = self.min_2
#     def info(self):
#         return 'Pair'
#     def __str__(self):
#         return f"{self.number1}{self.separator}{self.number2}"
# # --------- TTime
# class TTime(Pair):
#     def __init__(self, hour, minute):
#         super().__init__(hour,minute,0,23,0,59, ':')
#     def info(self):
#         return 'TTime'
# # -------- TMoney
# class TMoney(Pair):
#     def __init__(self, grn, coins):
#         super().__init__(grn,coins,0, math.inf,0,99,'.')
#     def info(self):
#         return 'TMoney'
# # ------------
# t1 = TTime(3,59)
# m1 = TMoney(23,99)
#
# obj = t1
# print(obj.info())
# obj = m1
# print(obj.info())

# ----
# t1 = TTime(3,59)
# print(t1)
# t1.increase()
# print(t1)
# ----
# m1 = TMoney(23,99)
# print(m1)
# m1.increase()
# print(m1)
# ----
# my_list:list[Pair] = [
#     TMoney(1,1),
#     TTime(2,1),
#     TMoney(2,1),
#     TTime(12,12),
#     TMoney(3,1),
# ]
# # --- визначити скільки є грошей-об"єктів TMoney
# count = 0
# for obl in my_list:
#     if isinstance(obl, TMoney):
#         count += 1
# print(count)

# Створіть ієрархію: Vehicle → Car, Truck, Motorcycle. Додайте метод info() з super().
# Створіть клас Employee з полями name, salary. На основі — Manager(bonus), Developer(language).
# Створіть міксини Serializable (to_json) та Printable (display). Застосуйте до класу User.
# Створіть ієрархію виключень: AppError → ValidationError, DatabaseError, AuthError.
# Створіть систему GUI-елементів: Widget → Button, TextInput, Checkbox з методом render().
# ======= MRO =======
# ======================
# class A:
#     def hello(self):
#         print("Hello from A")
#
# class B:
#     def hello(self):
#         print("Hello from B")
#
#
# class C(A,B):
#     pass
#
# obj = C()
# obj.hello()
# print(C.mro())
#
# ====================
# class A:
#     def hello(self):
#         print("Hello from A")
# class B(A):
#     pass
# class C(A):
#     pass
# class D(B, C):
#     pass
#
# obj = D()
# obj.hello()
# print(D.__mro__)
# ======================
# class A:
#     def hello(self):
#         print("Hello from A")
#
#
# class B(A):
#     def hello(self):
#         print("Hello from B")
#
#
# class C(A):
#     def hello(self):
#         print("Hello from C")
#
#
# class D(B, C):
#     pass
#
#
# obj = D()
# obj.hello()
# print(D.__mro__)
# ============= err MRO====
# class A:
#     pass
# class B:
#     pass
# # -------------
# class C(A, B):
#     pass
# class D(B, A):
#     pass
# # -------------
# class E(C, D):
#     pass
# ===================
# class Animal: pass
# class Dog(Animal): pass
# class Cat(Animal): pass
#
#
# dog = Dog()
# print(isinstance(dog, Dog))     # True
# print(isinstance(dog, Animal))  # True — Dog є Animal
# print(isinstance(dog, Cat))     # False
#
# # issubclass(Клас1, Клас2) — перевіряє, чи Клас1 є нащадком Клас2
#
#
# print(issubclass(Dog, Animal))  # True
# print(issubclass(Cat, Animal))  # True
# print(issubclass(Dog, Cat))     # False
#
#
# print(type(dog))  # <class ‘__main__.Dog’>
# print(type(dog) == Dog)  # True — точний тип

# #============== Комплексні завдання з класами ======
# Створіть систему бібліотеки: клас Book(title, author, isbn), Library з методами add_book(), find_by_author(), remove_book(), show_all(). Використайте __str__, __len__.
# Створіть систему банку: BankAccount(owner, balance) з deposit(), withdraw(), transfer(). Додайте SavingsAccount(interest_rate) з нарахуванням відсотків.
# Створіть систему інтернет-магазину: Product(name, price), Cart з add(), remove(), total(). Використайте __iter__, __len__, __str__.
# Створіть гру "Бій": клас Character(name, hp, attack) з методом fight(). Створіть Warrior, Mage, Archer з унікальними здібностями.
# Реалізуйте клас LinkedList з __iter__, __len__, __str__, __getitem__. Додайте append(), remove(), find().
# Створіть систему університету: Person → Student, Teacher. Course з add_student(), set_teacher(). Виведіть розклад.
# Реалізуйте простий ORM: Model з полями Field(type, required). Додайте save(), validate(), to_dict().
# #============== Абстрактні класи та поліморфізм ======
# ==========abstract===================
# from abc import ABC, abstractmethod
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):  # ОБОВ’ЯЗКОВИЙ
#         pass
#
#     @abstractmethod
#     def perimeter(self):  # ОБОВ’ЯЗКОВИЙ
#         pass
#
# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r
#     def area(self):
#         return 3.14 * self.r ** 2
#     def perimeter(self):
#         return 2 * 3.14 * self.r
# # -------------
# s = Shape()
# ========= 2 =========
# from abc import ABC, abstractmethod
# from math import pi
#
# # Абстрактний клас Shape задає спільний інтерфейс для всіх фігур.
# class Shape(ABC):
#     @abstractmethod
#     def area(self) -> float:
#         """Повертає площу фігури"""
#         pass
#     @abstractmethod
#     def perimeter(self) -> float:
#         """Повертає периметр фігури"""
#         pass
# # Клас Circle (описує коло) є конкретною реалізацією абстрактного класу Shape.
# class Circle(Shape):
#     def __init__(self, r: float) -> None:
#         self.r = r
#     def area(self) -> float:
#         return pi * self.r ** 2
#     def perimeter(self) -> float:
#         return 2 * pi * self.r
# # Клас Rectangle також є нащадком Shape.
# class Rectangle(Shape):
#     def __init__(self, width: float, height: float) -> None:
#         self.width = width
#         self.height = height
#     def area(self) -> float:
#         return self.width * self.height
#     def perimeter(self) -> float:
#         return 2 * (self.width + self.height)
#
# # Функція print_shape_info приймає параметр типу Shape.
# # Це означає, що їй можна передати будь-який об’єкт класу-нащадка Shape:
# # Функція не залежить від конкретного класу, бо знає, що кожна Shape має area() і perimeter().
# def print_shape_info(shape: Shape) -> None:
#     print(f"Площа: {shape.area():.2f}")
#     print(f"Периметр: {shape.perimeter():.2f}")
# # Список shapes має тип list[Shape].
# # Це означає, що в ньому можуть зберігатися нащадки Shape.
# shapes: list[Shape] = [
#     Circle(5),
#     Rectangle(4, 6),
#     Circle(23),
# ]
#
# # У циклі ми не перевіряємо, яка саме фігура перед нами.
# # Для кожного об’єкта викликається один і той самий метод area(),
# # але фактична реалізація залежить від конкретного класу:
# # для Circle – формула кола, для Rectangle – прямокутника, для Square – квадрата.
# total_area: float = 0
#
# for shape in shapes:
#     print_shape_info(shape)
#     total_area += shape.area()
#     print()
#
# print(f"Загальна площа всіх фігур: {total_area:.2f}")
#============== 3 ====================
# from dataclasses import dataclass
#
# @dataclass
# class Point:
#     x: float
#     y: float
# p1 = Point(1.0, 2.0)
# p2 = Point(1.0, 2.0)
# print(p1)       # Point(x=1.0, y=2.0)
# print(p1 == p2)  # True

# ===========================

# ===========================
# Створіть абстрактний клас Shape з абстрактними методами area() та perimeter(). Реалізуйте Circle, Rectangle, Triangle.
# Створіть абстрактний клас Animal зі звуком speak(). Реалізуйте Dog, Cat, Parrot. Створіть список тварин і виведіть звуки поліморфно.
# Створіть абстрактний клас Transport з абстрактною властивістю max_speed. Реалізуйте Car, Bicycle, Airplane.
# Продемонструйте Duck Typing: створіть клас Duck та Robot з однаковим методом quack(). Напишіть функцію, що приймає обидва.
# Створіть абстрактний клас Logger з методами log(), error(), warning(). Реалізуйте ConsoleLogger та FileLogger.
# Створіть ієрархію Payment: абстрактний клас з методом pay(amount).
# Реалізуйте CashPayment, CardPayment, CryptoPayment.
# from abc import ABC, abstractmethod
# class Payment(ABC):
#     def say_hello(self):
#         print("Hello, world!")
#     @abstractmethod
#     def pay(self, amount: int) -> None:
#         pass
# # ----
# class CashPayment(Payment):
#     def pay(self, amount: int) -> None:
#         print(f'{amount} grn')
# class CardPayment(Payment):
#     def pay(self, amount: int) -> None:
#         print(f'{amount} with card')
# class CryptoPayment(Payment):
#     def pay(self, amount: int) -> None:
#         print(f'{amount} B')
# #         ----
# paymens_list: list[Payment] = [
#     CashPayment(),
#     CardPayment(),
#     CryptoPayment(),
#     CardPayment(),
# ]
# for payment in paymens_list:
#     payment.say_hello()
#     payment.pay(100)
# Напишіть функцію process_shapes(shapes), яка приймає список фігур і виводить площу та периметр кожної.
# #============== Декоратори та dataclasses ======
# from dataclasses import dataclass
#
# @dataclass
# class Point:
#     x: float
#     y: float
# p1 = Point(1.0, 2.0)
# p2 = Point(1.0, 2.0)
# print(p1)       # Point(x=1.0, y=2.0)
# print(p1 == p2)  # True


# Напишіть декоратор класу add_greeting, який додає метод greet() до будь-якого класу.
# Створіть dataclass Point(x, y) з методом distance_to(other), який обчислює відстань до іншої точки.
# Створіть frozen dataclass Color(r, g, b) та спробуйте змінити значення після створення. Обробіть помилку.
# Створіть dataclass Student(name, age, grades) з значенням за замовчуванням для grades (порожній список через field()). Додайте метод average_grade().
# Створіть ієрархію dataclass: Person(name, age) → Employee(salary) → Manager(department).
# Напишіть декоратор класу singleton, який гарантує, що клас матиме лише один екземпляр.
# Створіть dataclass Config(host, port, debug) з kw_only=True та значеннями за замовчуванням.
# ========== proptocol
# from typing import Protocol
# from math import pi
#
# # Protocol описує не конкретний клас-предок,
# # а набір методів, які повинен мати об'єкт.
# class ShapeProtocol(Protocol):
#     def area(self) -> float:
#         ...
#     def perimeter(self) -> float:
#         ...
# class Circle:
#     def __init__(self, r: float) -> None:
#         self.r = r
#
#     def area(self) -> float:
#         return pi * self.r ** 2
#
#     def perimeter(self) -> float:
#         return 2 * pi * self.r
# class Rectangle:
#     def __init__(self, width: float, height: float) -> None:
#         self.width = width
#         self.height = height
#
#     def area(self) -> float:
#         return self.width * self.height
#
#     def perimeter(self) -> float:
#         return 2 * (self.width + self.height)
#
# def print_shape_info(shape: ShapeProtocol) -> None:
#     print(f"Площа: {shape.area():.2f}")
#     print(f"Периметр: {shape.perimeter():.2f}")
# shapes: list[ShapeProtocol] = [
#     Circle(5),
#     Rectangle(4, 6)
# ]
#
# total_area: float = 0
#
# for shape in shapes:
#     print_shape_info(shape)
#     total_area += shape.area()
#     print()
#
# print(f"Загальна площа: {total_area:.2f}")
# ===========  2 =============
# from typing import Protocol
#
#
# # Перший протокол:
# # об'єкт повинен мати метод print_info()
# class Printable(Protocol):
#     def print_info(self) -> None:
#         ...
# # Другий протокол:
# # об'єкт повинен мати метод save()
# class Savable(Protocol):
#     def save(self, filename: str) -> None:
#         ...
#
# # Клас Report явно успадковує два протоколи:
# # Printable і Savable.
# # Тому він повинен мати методи print_info() і save().
# class Report(Printable, Savable):
#     def __init__(self, title: str, text: str) -> None:
#         self.title = title
#         self.text = text
#     def print_info(self) -> None:
#         print(f"Звіт: {self.title}")
#         print(self.text)
#     def save(self, filename: str) -> None:
#         with open(filename, "w", encoding="utf-8") as file:
#             file.write(f"{self.title}\n")
#             file.write(self.text)
# # Об'єднаний протокол:
# # об'єкт повинен одночасно відповідати Printable і Savable
# class PrintableSavable(Printable, Savable, Protocol):
#     pass
# # Функція приймає об'єкт, який одночасно:
# # 1) можна вивести на екран;
# # 2) можна зберегти у файл.
# def process_document(document: PrintableSavable) -> None:
#     document.print_info()
#     document.save("report.txt")
#
#
# report = Report(
#     "Продажі за місяць",
#     "У цьому звіті наведено коротку інформацію про продажі."
# )
#
# process_document(report)
# ================================
# Протокол Drawable
# Створіть протокол Drawable, який вимагає метод draw() -> None. Реалізуйте класи Circle, Rectangle, Triangle, які мають метод draw(). Створіть список об’єктів різних класів і в циклі викличте для кожного draw().
# Протокол Speakable
# Створіть протокол Speakable, який описує метод speak() -> str. Реалізуйте класи Dog, Cat, Parrot. Створіть функцію make_sound(obj: Speakable) -> None, яка виводить результат методу speak().
# Протокол Measurable
# Створіть протокол Measurable, який вимагає метод measure() -> float. Реалізуйте класи Room, Road, Cable, де measure() повертає площу кімнати, довжину дороги або довжину кабелю.
# Протокол ShapeProtocol
# Створіть протокол для геометричних фігур із методами area() -> float і perimeter() -> float. Реалізуйте класи Circle і Rectangle. Створіть список list[ShapeProtocol] і знайдіть загальну площу всіх фігур.
# Протокол Printable
# Створіть протокол Printable, який вимагає метод print_info() -> None. Реалізуйте класи Student, Book, Product. Створіть функцію, яка приймає Printable і виводить інформацію про об’єкт.
# Протокол Savable
# Створіть протокол Savable, який описує метод save(filename: str) -> None. Реалізуйте класи TextDocument і Report, які зберігають свої дані у файл. Перевірте роботу методу save().
# Кілька протоколів одночасно
# Створіть два протоколи: Printable з методом print_info() і Savable з методом save(filename: str). Реалізуйте клас Invoice, який відповідає обом протоколам. Створіть функцію, яка приймає об’єкт, виводить його інформацію і зберігає у файл.
# Протокол із властивістю
# Створіть протокол HasName, який вимагає властивість name: str. Реалізуйте класи User, Company, City. Створіть функцію print_name(obj: HasName) -> None, яка виводить назву або ім’я об’єкта.
# Протокол Payable
# Створіть протокол Payable, який вимагає метод calculate_payment() -> float. Реалізуйте класи Employee, Freelancer, Contractor, у яких оплата обчислюється по-різному. Створіть список працівників і знайдіть загальну суму виплат.
# Протокол для обробки повідомлень
# Створіть протокол MessageSender, який вимагає метод send(message: str) -> None. Реалізуйте класи EmailSender, SmsSender, TelegramSender. Створіть функцію notify(sender: MessageSender, message: str) -> None, яка надсилає повідомлення через будь-який тип відправника.
# =============TypeVar ===================
# from typing import TypeVar
#
# T = TypeVar("T")
#
#
# def first_item(items: list[T]) -> T:
#     return items[0]
#
#
# number: int = first_item([10, 20, 30])
# word: str = first_item(["Python", "Java", "C++"])
#
# print(number)
# print(word)
# ======================
# from typing import TypeVar
#
# class Shape:
#     def area(self) -> float:
#         ...
#
# S = TypeVar("S", bound=Shape)
#
# def largest_by_area(items: list[S]) -> S:
#     return max(items, key=lambda item: item.area())
# =====================
# from typing import TypeVar
# T = TypeVar("T", int, float)
#
# def double(value: T) -> T:
#     return value * 2
# a: int = double(10)
# b: float = double(3.5)

# =============================
# from typing import TypeVar
# from math import pi
#
# class Shape:
#     def area(self) -> float:
#         ...
#
# S = TypeVar("S", bound=Shape)
#
# class Circle(Shape):
#     def __init__(self, radius: float) -> None:
#         self.radius = radius
#
#     def area(self) -> float:
#         return pi * self.radius ** 2
#
#     def __str__(self) -> str:
#         return f"Коло з радіусом {self.radius}"
#
# class Square(Shape):
#     def __init__(self, side: float) -> None:
#         self.side = side
#     def area(self) -> float:
#         return self.side ** 2
#     def __str__(self) -> str:
#         return f"Квадрат зі стороною {self.side}"
#
#
# def largest_by_area(items: list[S]) -> S:
#     return max(items, key=lambda item: item.area())
#
#
# shapes: list[Shape] = [
#     Circle(3),
#
#     Square(5)
# ]
#
# largest_shape: Shape = largest_by_area(shapes)
#
# print("Усі фігури:")
#
# for shape in shapes:
#     print(f"{shape}: площа = {shape.area():.2f}")
#
# print()
# print(f"Фігура з найбільшою площею: {largest_shape}")
# print(f"Її площа: {largest_shape.area():.2f}")
# ================================
# Функція identity
# Створіть функцію identity(value: T) -> T, яка приймає значення будь-якого типу і повертає його без змін. Перевірте роботу функції для int, str, float.
# Перший елемент списку
# Створіть функцію first_item(items: list[T]) -> T, яка повертає перший елемент списку. Перевірте її для списку чисел, рядків і логічних значень.
# Останній елемент списку
# Створіть функцію last_item(items: list[T]) -> T, яка повертає останній елемент списку. Використайте TypeVar, щоб тип результату відповідав типу елементів списку.
# Вибір першого значення
# Створіть функцію choose_first(a: T, b: T) -> T, яка повертає перший із двох переданих аргументів. Перевірте функцію для чисел і рядків.
# Обмін місцями
# Створіть функцію swap(a: T, b: T) -> tuple[T, T], яка приймає два значення одного типу і повертає їх у зворотному порядку.
# Повторення значення
# Створіть функцію repeat_value(value: T, count: int) -> list[T], яка повертає список, що містить передане значення count разів.
# Пошук елемента
# Створіть функцію contains_item(items: list[T], item: T) -> bool, яка перевіряє, чи міститься елемент у списку. Тип елемента має відповідати типу елементів списку.
# Додавання елемента до списку
# Створіть функцію add_item(items: list[T], item: T) -> list[T], яка додає елемент до списку і повертає оновлений список.
# Отримання елемента за індексом
# Створіть функцію get_item(items: list[T], index: int) -> T, яка повертає елемент списку за заданим індексом.
# Фільтрація за умовою
# Створіть функцію filter_items(items: list[T], condition: Callable[[T], bool]) -> list[T], яка повертає тільки ті елементи списку, для яких функція condition повертає True. Перевірте приклад для списку чисел і списку рядків.
# ================================

# ================= GENERIC ===============
# from typing import Generic, TypeVar
#
# T = TypeVar("T")
# class Box(Generic[T]):
#     def __init__(self, value: T) -> None:
#         self.value = value
#
#     def get_value(self) -> T:
#         return self.value
#
#
# int_box: Box[int] = Box(100)
# str_box: Box[str] = Box("Python")
#
# number: int = int_box.get_value()
# text: str = str_box.get_value()
#
# print(number)
# print(text)

# ================================
# from typing import Generic, TypeVar
#
# K = TypeVar("K")
# V = TypeVar("V")
#
#
# class Pair(Generic[K, V]):
#     def __init__(self, key: K, value: V) -> None:
#         self.key = key
#         self.value = value
#
#     def get_key(self) -> K:
#         return self.key
#
#     def get_value(self) -> V:
#         return self.value
#
#     def __str__(self) -> str:
#         return f"{self.key}: {self.value}"
#
#
# student_age: Pair[str, int] = Pair("Ivan", 20)
# product_price: Pair[str, float] = Pair("Laptop", 25999.99)
# id_name: Pair[int, str] = Pair(101, "Python")
#
# print(student_age)
# print(product_price)
# print(id_name)
# ============ 3 ====================
# from typing import Generic, TypeVar
#
# K = TypeVar("K")
# V = TypeVar("V")
#
#
# class Storage(Generic[K, V]):
#     def __init__(self) -> None:
#         self.data: dict[K, V] = {}
#
#     def add(self, key: K, value: V) -> None:
#         self.data[key] = value
#
#     def get(self, key: K) -> V:
#         return self.data[key]
#
#     def items(self) -> dict[K, V]:
#         return self.data
#
#
# grades: Storage[str, int] = Storage()
# grades.add("Ivan", 90)
# grades.add("Olena", 95)
#
# products: Storage[int, str] = Storage()
# products.add(101, "Keyboard")
# products.add(102, "Mouse")
#
# print(grades.items())
# print(products.items())
# ============= covariant=True ===================
# from typing import Generic, TypeVar
# class Animal:
#     pass
# class Dog(Animal):
#     pass
#
# T_co = TypeVar("T_co", covariant=True)
#
# class Producer(Generic[T_co]):
#     def __init__(self, value: T_co) -> None:
#         self.value = value
#     def get(self) -> T_co:
#         return self.value
#
# def use_animal_producer(producer: Producer[Animal]) -> None:
#     animal = producer.get()
#     print(animal)
#
#
# dog_producer: Producer[Dog] = Producer(Dog())
# use_animal_producer(dog_producer)
# ================================
# from typing import Generic, TypeVar
#
# class Animal:
#     pass
# class Dog(Animal):
#     pass
#
# T_contra = TypeVar("T_contra", contravariant=True)
#
# class Consumer(Generic[T_contra]):
#     def consume(self, value: T_contra) -> None:
#         print(value)
#
# def feed_dog(consumer: Consumer[Dog]) -> None:
#     consumer.consume(Dog())
#
# animal_consumer: Consumer[Animal] = Consumer()
# feed_dog(animal_consumer)
# ========================
# Generic-клас Box[T]
# Створіть клас Box(Generic[T]), який зберігає одне значення типу T. Реалізуйте методи get_value() -> T і set_value(value: T) -> None. Перевірте роботу для Box[int], Box[str], Box[float].
# Generic-клас Pair[K, V]
# Створіть клас Pair(Generic[K, V]), який зберігає пару “ключ – значення”. Реалізуйте методи get_key() -> K, get_value() -> V, set_value(value: V) -> None. Приклади: Pair[str, int], Pair[int, str].
# Generic-клас Storage[T]
# Створіть клас Storage(Generic[T]), який зберігає список елементів одного типу. Реалізуйте методи add(item: T) -> None, get_all() -> list[T], get_first() -> T. Перевірте для списку товарів, чисел або студентів.
# Generic-клас Stack[T]
# Створіть клас стеку Stack(Generic[T]). Реалізуйте методи push(item: T) -> None, pop() -> T, peek() -> T, is_empty() -> bool. Перевірте роботу для Stack[int] і Stack[str].
# Generic-клас Queue[T]
# Створіть клас черги Queue(Generic[T]). Реалізуйте методи enqueue(item: T) -> None, dequeue() -> T, is_empty() -> bool. Покажіть приклади для черги повідомлень Queue[str] і черги чисел Queue[int].
# Generic-клас Repository[T]
# Створіть клас Repository(Generic[T]), який зберігає об’єкти певного типу. Реалізуйте методи add(item: T) -> None, remove(item: T) -> None, get_all() -> list[T]. Створіть класи Student і Product, а потім приклади Repository[Student] і Repository[Product].
# Generic-клас Result[T]
# Створіть клас Result(Generic[T]), який зберігає результат операції: значення типу T або повідомлення про помилку. Поля: value: T | None, error: str | None. Реалізуйте метод is_success() -> bool.
# Generic-клас Response[T]
# Створіть клас Response(Generic[T]), який імітує відповідь від сервера. Поля: data: T, status_code: int, message: str. Створіть приклади Response[str], Response[list[str]], Response[dict[str, int]].
# Generic-клас Cache[K, V]
# Створіть клас Cache(Generic[K, V]), який зберігає дані у словнику dict[K, V]. Реалізуйте методи set(key: K, value: V) -> None, get(key: K) -> V, delete(key: K) -> None. Приклад: Cache[str, int], Cache[int, str].
# Generic-клас з обмеженням TypeVar
# Створіть базовий клас Shape з методом area() -> float. Створіть класи Circle, Rectangle, Square. Оголосіть S = TypeVar("S", bound=Shape) і створіть клас ShapeCollection(Generic[S]), який зберігає тільки фігури певного типу. Реалізуйте методи add(shape: S) -> None, total_area() -> float, largest() -> S.
# ------------
# Розробіть клас для зберігання результату операції. Операція може повертати число, рядок, список товарів або об’єкт користувача. Клас має зберігати результат, ознаку успішності та повідомлення про помилку.
# Розробіть клас відповіді від API. Дані у відповіді можуть бути різними: один користувач, список користувачів, список товарів або текстове повідомлення. Клас має зберігати дані, код статусу та повідомлення.
# Створіть універсальне сховище для об’єктів однієї сутності. Воно має вміти додавати об’єкти, повертати всі об’єкти та знаходити об’єкт за індексом. Перевірте роботу на студентах, товарах і книгах.
# Розробіть клас кешу, який зберігає значення за ключем. Ключами можуть бути рядки або числа, а значеннями – користувачі, товари, числа або рядки.
# Створіть клас сторінки результатів пошуку. На сторінці можуть бути товари, студенти, книги або статті. Клас має зберігати список елементів, номер сторінки та кількість елементів на сторінці.
# Розробіть клас історії дій користувача. Він має зберігати список подій одного типу: текстові повідомлення, замовлення, записи входу в систему або помилки.
# Створіть універсальну чергу обробки задач. У черзі можуть бути повідомлення, замовлення, заявки або файли для обробки. Реалізуйте додавання задачі, отримання першої задачі та перевірку порожньої черги.
# Розробіть клас журналу подій. Кожен запис журналу має містити час створення і дані події. Дані події можуть бути рядком, словником або окремим об’єктом події.
# Створіть клас для зберігання пари зв’язаних значень: назва товару – ціна, id користувача – ім’я, назва групи – кількість студентів.
# Розробіть клас колекції геометричних фігур. У колекції можуть зберігатися тільки кола, тільки прямокутники або будь-які фігури. Додайте можливість обчислити загальну площу та знайти фігуру з найбільшою площею.
# ================= descriptor ===
# class Pension:
#     def __init__(self, min_age):
#         self.min_age = min_age
#     def __set__(self, instance, value):
#         if value<self.min_age:
#             raise Exception('Err not valid')
#         self.value = value
#     def __get__(self, instance, owner):
#         return  self.value
# # ----
# class Person:
#     age = Pension(65)
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def __str__(self):
#         return f'{self.name} - {self.age}'
# # ---------------
#
# p = Person('John', 16)
# print(p)
# ========================
# Перевірка віку користувача
# Створіть клас AgeDescriptor, який дозволяє записувати вік лише як ціле число від 0 до 120. Якщо значення некоректне – генеруйте ValueError. Використайте дескриптор у класі Person.
# Перевірка ціни товару
# Створіть дескриптор PriceDescriptor, який дозволяє встановлювати ціну товару тільки як додатне число. Використайте його в класі Product для атрибута price.
# Автоматичне обрізання пробілів у рядку
# Створіть дескриптор TrimmedString, який під час запису рядка автоматично видаляє зайві пробіли на початку і в кінці. Використайте його для атрибутів first_name і last_name у класі Student.
# Заборона порожнього рядка
# Створіть дескриптор NonEmptyString, який не дозволяє записати порожній рядок. Використайте його у класі Book для полів title і author.
# Перевірка оцінки студента
# Створіть дескриптор GradeDescriptor, який дозволяє встановлювати оцінку лише в діапазоні від 1 до 100. Використайте його у класі ExamResult.
# Контроль email-адреси
# Створіть дескриптор EmailDescriptor, який перевіряє, чи містить email символ @ і крапку після нього. Використайте його у класі User.
# Атрибут тільки для читання після першого встановлення
# Створіть дескриптор ReadOnceDescriptor, який дозволяє встановити значення атрибута лише один раз. Повторна спроба змінити значення має викликати помилку. Використайте його для поля passport_number у класі Citizen.
# Автоматичне перетворення значення у верхній регістр
# Створіть дескриптор UpperCaseString, який під час запису перетворює рядок у верхній регістр. Використайте його для поля code у класі Course.
# Обмеження довжини рядка
# Створіть дескриптор LimitedLengthString, який дозволяє записувати рядок довжиною не більше 20 символів. Використайте його для поля username у класі Account.
# Лічильник звернень до атрибута
# Створіть дескриптор AccessCounter, який рахує, скільки разів було прочитано певний атрибут. Використайте його у класі Document для поля title і виведіть кількість звернень після кількох читань.
# ----
# 1. **Профіль користувача сайту**
#    Створіть дескриптор для поля `username`, який не дозволяє порожній рядок, автоматично прибирає пробіли на початку і в кінці та перевіряє, що довжина імені не менша за 3 символи. Використайте його у класі `UserProfile`.
#
d
#
# 3. **Товар в інтернет-магазині**
#    Створіть дескриптор для поля `price`, який дозволяє встановлювати тільки число більше 0. Використайте його у класі `Product`. Перевірте роботу на товарах із коректною та некоректною ціною.
#
# 4. **Складський облік товарів**
#    Створіть дескриптор для поля `quantity`, який дозволяє записувати лише ціле число від 0 і більше. Використайте його у класі `WarehouseItem`.
#d
# 5. **Банківський рахунок**
#    Створіть дескриптор для поля `balance`, який не дозволяє встановити від’ємне значення балансу. Використайте його у класі `BankAccount`.
#
# 6. **Дані студента в електронному журналі**
#    Створіть дескриптор для поля `grade`, який дозволяє записувати тільки оцінки від 1 до 100. Використайте його у класі `StudentResult`.
#
# 7. **Налаштування знижки в магазині**
#    Створіть дескриптор для поля `discount`, який дозволяє значення лише в межах від 0 до 70 відсотків. Використайте його у класі `DiscountRule`.
#
# 8. **Бронювання готельного номера**
#    Створіть дескриптор для поля `nights`, який дозволяє тільки ціле число від 1 до 30. Використайте його у класі `HotelBooking`.
#
# 9. **Температура в системі “розумний дім”**
#    Створіть дескриптор для поля `temperature`, який дозволяє встановлювати температуру тільки в межах від 10 до 35 градусів. Використайте його у класі `SmartThermostat`.
#
# 10. **Дані автомобіля в сервісній системі**
#     Створіть дескриптор для поля `mileage`, який дозволяє встановлювати тільки невід’ємне число. Використайте його у класі `CarServiceRecord`.
#
# 11. **Онлайн-курс**
#     Створіть дескриптор для поля `duration_hours`, який дозволяє записувати лише додатне число годин. Використайте його у класі `OnlineCourse`.
#
# 12. **Замовлення в службі доставки**
#     Створіть дескриптор для поля `weight`, який дозволяє встановлювати вагу посилки лише в межах від 0.1 до 30 кг. Використайте його у класі `DeliveryOrder`.
#
# 13. **Облік працівників**
#     Створіть дескриптор для поля `salary`, який дозволяє встановлювати тільки додатне число. Використайте його у класі `Employee`.
#
# 14. **Налаштування пароля**
#     Створіть дескриптор для поля `password`, який перевіряє, що пароль має не менше 8 символів і містить хоча б одну цифру. Використайте його у класі `UserSecuritySettings`.
#
# 15. **Медичний запис пацієнта**
#     Створіть дескриптор для поля `pulse`, який дозволяє записувати пульс тільки в межах від 40 до 200 ударів на хвилину. Використайте його у класі `PatientRecord`.

# =========== МЕТАКЛАСИ ====================
# class HandlerMeta(type):
#     def __new__(cls, name, bases, attrs):
#         # Не перевіряємо базовий клас
#         if name != "BaseHandler":
#             if "handle" not in attrs:
#                 raise TypeError(f"Клас {name} повинен мати метод handle(self, event)")
#
#         return super().__new__(cls, name, bases, attrs)
#
#
# class BaseHandler(metaclass=HandlerMeta):
#     pass
#
#
# class UserCreatedHandler(BaseHandler):
#     def handle(self, event):
#         print(f"Створено користувача: {event}")
#
#
# class OrderPaidHandler(BaseHandler):
#     def handle(self, event):
#         print(f"Оплачено замовлення: {event}")
#
#
# handler = UserCreatedHandler()
# handler.handle("John")
# ----------
# class LoggingMeta(type):
#     def __new__(mcls, name, bases, namespace):
#         # Цей код виконується під час створення класу
#         print(f"Створюється клас: {name}")
#         # Створюємо клас стандартним способом
#         return super().__new__(mcls, name, bases, namespace)
#
#
# class User(metaclass=LoggingMeta):
#     # Клас User створюється через LoggingMeta
#     pass
# -----------
# ===============================
# 1. **Контроль структури сервісного класу**
#
# Створіть метаклас `ServiceMeta`, який перевіряє, що кожен клас-сервіс має метод `run()`.
#
# Створіть базовий клас `BaseService`, який використовує цей метаклас. Далі створіть класи `EmailService`, `SmsService`, `ReportService`. Кожен із них має реалізувати метод `run()`.
#
# Перевірте, що при створенні класу без методу `run()` виникає помилка.
#
# ---
#
# 2. **Автоматична реєстрація моделей**
#
# Створіть метаклас `ModelMeta`, який автоматично додає всі створені класи моделей у словник `registry`.
#
# Створіть базовий клас `BaseModel`, а від нього класи `User`, `Product`, `Order`.
#
# Після створення класів виведіть реєстр моделей у такому вигляді:
#
# ```python
# {
#     "User": User,
#     "Product": Product,
#     "Order": Order
# }
# ```
#
# ---
#
# 3. **Перевірка наявності назви таблиці**
#
# Створіть метаклас `TableMeta`, який перевіряє, що кожен клас моделі має атрибут `table_name`.
#
# Створіть базовий клас `BaseTable`, а від нього класи `UserTable`, `ProductTable`, `OrderTable`.
#
# Кожен клас має містити назву таблиці, наприклад:
#
# ```python
# table_name = "users"
# ```
#
# Перевірте, що клас без `table_name` створити неможливо.
#
# ---
#
# 4. **Автоматичне додавання поля `created_at`**
#
# Створіть метаклас `TimestampMeta`, який під час створення кожного класу автоматично додає йому атрибут `created_at`.
#
# Атрибут має містити дату і час створення класу.
#
# Створіть класи `User`, `Product`, `Order` і виведіть значення їхнього атрибута `created_at`.
#
# ---
#
# 5. **Перевірка стилю назв атрибутів**
#
# Створіть метаклас `SnakeCaseMeta`, який перевіряє, що всі користувацькі атрибути класу записані у стилі `snake_case`.
#
# Правильні назви:
#
# ```python
# first_name
# user_age
# product_price
# ```
#
# Неправильні назви:
#
# ```python
# firstName
# UserAge
# productPrice
# ```
#
# Створіть кілька класів і перевірте, що при неправильній назві атрибута виникає помилка.
#
# ---
#
# 6. **Автоматичне створення списку полів класу**
#
# Створіть метаклас `FieldsMeta`, який автоматично збирає всі користувацькі атрибути класу у список `fields`.
#
# Наприклад, для класу:
#
# ```python
# class UserForm(BaseForm):
#     name = str
#     email = str
#     age = int
# ```
#
# має автоматично створитися:
#
# ```python
# UserForm.fields == ["name", "email", "age"]
# ```
#
# Створіть класи `UserForm`, `ProductForm`, `OrderForm` і виведіть їхні списки полів.
#
# ---
#
# 7. **Перевірка типів полів моделі**
#
# Створіть метаклас `TypedFieldsMeta`, який перевіряє, що всі поля класу описані тільки дозволеними типами:
#
# ```python
# str
# int
# float
# bool
# ```
#
# Приклад правильного класу:
#
# ```python
# class Product(BaseModel):
#     name = str
#     price = float
#     available = bool
# ```
#
# Приклад неправильного класу:
#
# ```python
# class Product(BaseModel):
#     tags = list
# ```
#
# Перевірте, що при використанні недозволеного типу виникає помилка.
#
# ---
#
# 8. **Автоматичне додавання методу `describe()`**
#
# Створіть метаклас `DescribeMeta`, який автоматично додає до класу метод `describe()`, якщо такого методу немає.
#
# Метод має повертати рядок:
#
# ```python
# "Це об’єкт класу <назва_класу>"
# ```
#
# Створіть класи `User`, `Product`, `Order`. Створіть об’єкти цих класів і викличте для них метод `describe()`.
#
# ---
#
# 9. **Реєстрація команд консольної програми**
#
# Створіть метаклас `CommandMeta`, який автоматично додає всі класи команд у словник `commands`.
#
# Кожен клас команди має містити атрибут `command_name` і метод `execute()`.
#
# Створіть класи:
#
# ```python
# StartCommand
# StopCommand
# HelpCommand
# ```
#
# Після цього реалізуйте виклик команди за її текстовою назвою:
#
# ```python
# command = commands["start"]()
# command.execute()
# ```
#
# ---
#
# 10. **Перевірка класів API-контролерів**
#
# Створіть метаклас `ControllerMeta`, який перевіряє, що кожен клас контролера має атрибути:
#
# ```python
# route
# method
# ```
#
# а також метод:
#
# ```python
# handle()
# ```
#
# Створіть класи `UserController`, `ProductController`, `OrderController`.
#
# Приклад:
#
# ```python
# class UserController(BaseController):
#     route = "/users"
#     method = "GET"
#
#     def handle(self):
#         print("Обробка запиту користувачів")
# ```
#
# Перевірте, що клас без `route`, `method` або `handle()` створити неможливо.

