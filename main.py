import calculator
from school.grades import average
from school.students import students
from my_package.greetings import say_hello
from my_package.math_tools import add, multiply
from my_package import hello, add as package_add
from math import pi


# Створіть клас Book з полями title, author, year. Створіть 3 об'єкти різних книг.
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

# Створіть клас Circle з полем radius та методом area(), який повертає площу кола.
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self) -> float:
        return pi * self.radius ** 2


# Створіть клас User з приватним полем __password.
# Додайте методи set_password() та check_password().
class User:
    def __init__(self, password):
        self.__password = password

    def set_password(self, new_password):
        self.__password = new_password

    def check_password(self, password):
        return self.__password == password


print(calculator.add(10, 5))
print(calculator.subtract(10, 5))
print(calculator.multiply(10, 5))
print(calculator.divide(10, 5))

print(students)
print(average([10, 9, 12, 11]))
print(say_hello("Bober"))
print(add(3, 7))
print(multiply(4, 6))
print(hello("Andrii"))
print(package_add(8, 2))

book_1 = Book("Kobzar", "Taras Shevchenko", 1840)
book_2 = Book("1984", "George Orwell", 1949)
book_3 = Book("Harry Potter", "J. K. Rowling", 1997)

print(book_1.title, book_1.author, book_1.year)
print(book_2.title, book_2.author, book_2.year)
print(book_3.title, book_3.author, book_3.year)

user = User("qwerty123")
print(user.check_password("qwerty123"))
print(user.check_password("wrong"))
user.set_password("new_password")
print(user.check_password("new_password"))
