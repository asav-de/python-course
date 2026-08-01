# 1. Створити клас Dice, який представляє гральний кубик (одне поле faceCount -
#   кліькістьграней) і дозволяє генерувати випадкове число від 1 до кількості граней.

import math
from random import randint


class Dice:
    """Гральний кубик із заданою кількістю граней."""

    def __init__(self, num_of_faces):
        self.num_of_faces = num_of_faces

    def random_face(self) -> int:
        """Повертає випадкове число від 1 до кількості граней."""
        return randint(1, self.num_of_faces)
    
if __name__ == "__main__":
    my_dice = Dice(6)
    print(f" random num of Dice face is {my_dice.random_face()}")

#   Потім на основі цього класу створити клас , який дозволяє вказати не тільки кількість граней,
#   а й кількість спроб - attemptCount (при цьому як випадкове число повертається середнє значення).

class MultiRollDice(Dice):
    """Кубик, який кидається кілька разів і повертає середнє значення."""

    def __init__(self, num_of_faces, attempt_count: int):
        super().__init__(num_of_faces)
        self.attempt_count = attempt_count

    def multi_count(self) -> int:
        """Виконує attempt_count кидків і повертає середнє значення."""
        count: int = 0
        for _ in range(self.attempt_count):
            count += self.random_face()
        return count // self.attempt_count

if __name__ == "__main__":
    d: MultiRollDice = MultiRollDice(6, 5)
    print(d.multi_count())
    

# 2. Створіть абстрактний клас Shape з абстрактними методами area() та perimeter(). 
# Реалізуйте Circle, Rectangle, Triangle.

from abc import ABC, abstractmethod

class Shape(ABC):
    """Абстрактна геометрична фігура з площею та периметром."""

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    """Коло заданого радіуса."""

    def __init__(self, radius: float):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return math.pi * self.radius * 2
    
    def __str__(self):
        return f"Circle(radius={self.radius})"

    
class Rectangle(Shape):
    """Прямокутник заданої ширини та висоти."""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)
    
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


    
class Triangle(Shape):
    """Трикутник заданий трьома сторонами."""

    def __init__(self, a: float, b: float, c: float):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c) )
    
    def perimeter(self):
        return self.a + self.b + self.c
    
if __name__ == "__main__":
    c = Circle(5)
    r = Rectangle(4, 6)
    t = Triangle(3, 4, 5)

    print(f"c.area() = {c.area():.2f}, c.perimeter() = {c.perimeter():.2f}")
    print(f"r.area() = {r.area()}, r.perimeter() = {r.perimeter()}")
    print(f"t.area() = {t.area()}, t.perimeter() = {t.perimeter()}")

# 3. Створіть систему бібліотеки: клас Book(title, author, isbn), Library з методами add_book(), 
# find_by_author(), remove_book(), show_all(). Використайте __str__, __len__.

class Book:
    """Книга з назвою, автором та ISBN."""

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"Book(title='{self.title}', author='{self.author}', isbn='{self.isbn}')"

class Library:
    """Бібліотека, що зберігає колекцію книг."""

    def __init__(self):
        self.books = []

    def add_book(self, book: Book):
        self.books.append(book)

    def find_by_author(self, author):
        return [book for book in self.books if book.author == author]

    def remove_book(self, book: Book):
        self.books.remove(book)

    def show_all(self):
        for book in self.books:
            print(book)

    def __len__(self):
        return len(self.books)
    
if __name__ == "__main__":
    library = Library()
    library.add_book(Book("Book1", "Author1", "ISBN1"))
    library.add_book(Book("Book2", "Author2", "ISBN2"))
    library.add_book(Book("Book3", "Author1", "ISBN3"))
    for book in library.find_by_author("Author1"):
        print(book)
    print(len(library))

# 4. Створіть систему банку: BankAccount(owner, balance) з deposit(), withdraw(), transfer(). 
# Додайте SavingsAccount(interest_rate) з нарахуванням відсотків.

class BankAccount:
    """Банківський рахунок з власником та балансом."""

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, deposit):
        self.balance += deposit

    def withdraw(self, withdraw):
        self.balance -= withdraw

    def transfer(self, transfer):
        self.balance -= transfer

    def __str__(self) -> str:
        return (f"Bank owner is {self.owner}, his balance is {self.balance}")

class SavingAccount(BankAccount):
    """Ощадний рахунок з нарахуванням відсотків на баланс."""

    def interest_rate(self, percent):
        self.balance = self.balance * (1 + percent / 100)

if __name__ == "__main__":
    first_user = BankAccount('Fedor', 2700)
    print(first_user.__str__())

# 5. Створіть гру "Бій": клас Character(name, hp, attack) з методом fight(). 
# Створіть Warrior, Mage, Archer з унікальними здібностями.

class Character:
    """Персонаж гри з ім'ям, здоров'ям (hp) та силою атаки."""

    def __init__(self, name, hp, attack):
        self.name = name
        self.hp = hp
        self.attack = attack

    def fight(self, character):
        """Веде бій з іншим персонажем до смерті одного з них."""
        while self.hp > 0 and character.hp > 0:
            character.hp -= self.attack
            self.hp -= character.attack
        print(self.name if self.hp > 0 else character.name, "переміг")

if __name__ == "__main__":
    warrior: Character = Character("Warrior", 250, 33)
    mage: Character = Character("Mage", 100, 48)
    archer: Character = Character("Archer", 140, 40)

    archer.fight(warrior)

# 6. Реалізуйте клас LinkedList з __iter__, __len__, __str__, __getitem__. 
# Додайте append(), remove(), find().

class Node:
    """Вузол зв'язаного списку зі значенням і посиланням на наступний вузол."""

    def __init__(self, data, next):
        self.data = data
        self.next = next

class LinkedList:
    """Однонаправлений зв'язаний список."""

    def __init__(self):
       self.head = None

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current
            current = current.next
    
    def __len__(self):
        current = self.head
        count = 0
        while current is not None:
            current = current.next
            count += 1
        return count
    
    def __str__(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.data)
            current = current.next
        return " -> ".join(str(x) for x in result)
    
    def __getitem__(self, key):
        current = self.head
        index = 0
        while current is not None and key != index:
            index += 1
            current = current.next
        if key == index and current is not None:
            return current.data
        raise IndexError("list index out of range")

    def append(self, data):
        if self.head == None:
            self.head = Node(data, None)
        else:
            current = self.head
            while current.next != None:
                current = current.next
            current.next = Node(data, None)

    def remove(self, data):
        if self.head is None:
            return
        if self.head.data == data:
            self.head = self.head.next
            return
        prev = self.head
        current = self.head.next
        while current is not None and current.data != data :
            prev = current
            current = current.next
        if current is not None:
            prev.next = current.next

    def find(self, data) -> Node:
        if self.head is None:
            return
        if self.head.data == data:
            return self.head.data
        current = self.head
        while current.next is not None and current.data != data:
            current = current.next
        if current.data == data:
            return current.data
        return
    
if __name__ == "__main__":
    my_linked_list: LinkedList = LinkedList()
    my_linked_list.append(2)
    print(f"my_linked_list")

    print(my_linked_list[0])
    #print(my_linked_list[100])

# 7. Реалізуйте простий ORM: Model з полями Field(type, required). 
# Додайте save(), validate(), to_dict().

class Field:
    """Опис поля моделі: очікуваний тип значення та чи воно обов'язкове."""

    def __init__(self, field_type, required):

        self.field_type = field_type
        self.required = required

class Model:
    """Базовий клас простого ORM: збирає Field-атрибути нащадка та валідує дані."""

    _storage = []

    def __init__(self, **kwargs):
        self.fields = {}
        self.data = {}
        for name, value in self.__class__.__dict__.items():
            if isinstance(value, Field):
                self.fields[name] = value
        if self.validate(kwargs):
            for name, value in kwargs.items():
                self.data[name] = value

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        result = []
        for key, value in self.data.items():
            result.append(f"{key}: {value}")
        return ", ".join(result)            

    def validate(self, kwargs) -> bool:
        """Перевіряє обов'язковість та тип значень з kwargs згідно з self.fields."""
        for name, field in self.fields.items():
            if field.required and name not in kwargs:
                raise ValueError(f"{name} обов'язкове поле")
            if name in kwargs and not isinstance(kwargs[name], field.field_type):
                raise TypeError(f"{name} має бути {field.field_type}")
        return True

    def save(self):
        """Додає об'єкт у спільне зберігання Model._storage."""
        self._storage.append(self)

    def to_dict(self):
        """Повертає значення полів об'єкта як словник."""
        return self.data


class User(Model):
    """Модель користувача з обов'язковим ім'ям та необов'язковим віком."""

    name = Field(str, True)
    age = Field(int, False)

if __name__ == "__main__":
    user_andrii: User = User(name = "Andrii", age = 40)
    user_anna: User = User(name = "Anna", age = 36)
    print(user_andrii)
    user_anna.save()
    print(user_anna._storage)
    # user2 = User(age=36)      # без обов'язкового name





        





        





