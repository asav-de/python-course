# 1. Пошук елемента
# Створіть функцію contains_item(items: list[T], item: T) -> bool, яка перевіряє, 
# чи міститься елемент у списку. Тип елемента має відповідати типу елементів списку.

from typing import TypeVar, Generic

from lesson_12_oop import Circle, Rectangle, Shape

T = TypeVar("T")

def contains_item(items: list[T], item: T) -> bool:
    for res in items:
        if res == item and isinstance(res, type(items[0])):
            return True
    return False

# 2. Generic-клас Box[T]
# Створіть клас Box(Generic[T]), який зберігає одне значення типу T. 
# Реалізуйте методи get_value() -> T і set_value(value: T) -> None. 
# Перевірте роботу для Box[int], Box[str], Box[float].

class Box(Generic[T]):

    def __init__(self, value: T):
        self.value = value

    def get_value(self) -> T:
        return self.value

    def set_value(self, value: T) -> None:
        self.value = value

int_val: Box[int] = Box(3)
float_val: Box[float] = Box(2.4)
str_val: Box[str] = Box("string")

print(f"int_val = {int_val.get_value()}, float_val = {float_val.get_value()}, str_val = {str_val.get_value()}")

int_val.set_value(5)

print(f"new int_val = {int_val.get_value()}")

# 3. Generic-клас Repository[T]
# Створіть клас Repository(Generic[T]), який зберігає об’єкти певного типу. 
# Реалізуйте методи add(item: T) -> None, remove(item: T) -> None, get_all() -> list[T]. 
# Створіть класи Student і Product, а потім приклади Repository[Student] і Repository[Product].

class Repository[T]:

    def __init__(self):
        self.items: list[T] = []

    def add(self, item: T) -> None:
        self.items.append(item)

    def remove(self, item: T) -> None:
        self.items.remove(item)

    def get_all(self) -> list[T]:
        return self.items
    
class Student:

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student name is {self.name}, his/her age is {self.age}"
    
    def __repr__(self):
        return self.__str__()
    


class Product:

    def __init__(self, product_name: str, coast: int):
        self.product_name = product_name
        self.coast = coast

    def __str__(self):
        return f"Product is {self.product_name}, its coast {self.coast}"
    
    def __repr__(self):
        return self.__str__()

first_student: Student = Student("Laurian", 28)
product: Product = Product("TV", 450)

advertising: Repository = Repository()
stanford: Repository = Repository()

advertising.add(Product("Radio", 120))
stanford.add(Student("Maria", 34))

print(advertising.get_all())
print(stanford.get_all())

advertising.add(product)
stanford.add(first_student)

print(advertising.get_all())
print(stanford.get_all())

# 4. Створіть клас Result(Generic[T]), який зберігає результат операції: 
# значення типу T або повідомлення про помилку. 
# Поля: value: T | None, error: str | None. Реалізуйте метод is_success() -> bool.

class Result(Generic[T]):

    def __init__(self,value: T | None, error: str | None):
        self.value = value
        self.error = error

    def is_success(self) -> bool:
        if self.value:
            return True
        else:
            return False
        
# 5. Розробіть клас для зберігання результату операції. 
# Операція може повертати число, рядок, список товарів 
# або об’єкт користувача. Клас має зберігати результат, 
# ознаку успішності та повідомлення про помилку.

class Op_result(Generic[T]):
    
    def __init__(self, result: int | str | list[Product] | T, success: bool, error: str | None):
        self.result = result
        self.success = success
        self.error = error

    def get_result(self) -> int | str | list[Product] | T:
        if self.success:
            return self.result
        else:
            return self.error
        
# 6. Розробіть клас кешу, який зберігає значення за ключем. 
# Ключами можуть бути рядки або числа, а значеннями – користувачі, 
# товари, числа або рядки.

class Cache:
    
    def __init__(self):
        self.cache = {}

    def setter(self, key: str | int, value: T | int | str):
        self.cache[key] = value

    def getter(self, key: str | int) -> T | int | str:
        if key in self.cache:
            return self.cache[key]
        else:
            raise ValueError

# 7. Розробіть клас колекції геометричних фігур. 
# У колекції можуть зберігатися тільки кола, тільки прямокутники 
# або будь-які фігури. Додайте можливість обчислити загальну площу 
# та знайти фігуру з найбільшою площею.

S = TypeVar("S", bound=Shape)

class Shape_Collection(Generic[S]):

    def __init__(self):
        self.shapes: list[S] = []

    def add(self, shape: S) -> None:
        self.shapes.append(shape)

    def total_area(self) -> float:
        total_area: float = 0
        for shape in self.shapes:
            total_area += shape.area()
        return round(total_area, 2)
    
    def largest_by_area(self) -> S:
        return max(self.shapes, key=lambda shape: shape.area())
    
circle: Shape = Circle(4)
rectangle: Shape = Rectangle(7,4)

shape_coll: Shape_Collection = Shape_Collection()

shape_coll.add(circle)
shape_coll.add(rectangle)

print(shape_coll.largest_by_area())
print(shape_coll.total_area())

# 8. Створіть універсальну чергу обробки задач. У черзі можуть бути повідомлення, 
# замовлення, заявки або файли для обробки. Реалізуйте додавання задачі, 
# отримання першої задачі та перевірку порожньої черги.


class TaskQueue(Generic[T]):

    def __init__(self):
        self.queue: list[T] = []

    def setter(self, task: T) -> None:
        self.queue.append(task)

    def getter(self) -> T:
        if not self.is_empty():
            return self.queue.pop(0)
        raise ValueError("Queue is empty")
    
    def is_empty(self) -> bool:
        if not self.queue:
            return True
        return False
    
    
tasks: TaskQueue = TaskQueue()
tasks.setter("Завдання 1")
tasks.setter("Завдання 2")

print(tasks.getter())
print(tasks.getter())
#print(tasks.getter())

# 9. Розробіть клас відповіді від API. Дані у відповіді можуть бути різними: 
# один користувач, список користувачів, список товарів або текстове повідомлення. 
# Клас має зберігати дані, код статусу та повідомлення.

class API_answer[T]:

    def __init__(self, data: T, status_code: int, message: str):
        self.data = data
        self.status_code = status_code
        self.message = message

    def get_data(self) -> T:
        return self.data

    def is_success(self) -> bool:
        return 200 <= self.status_code < 300
    
response: API_answer[str] = API_answer("User not found", 404, "Error")
print(response.get_data())
print(response.status_code)
print(response.message)

# 10. Перевірка ціни товару
# Створіть дескриптор PriceDescriptor, який дозволяє встановлювати ціну 
# товару тільки як додатне число. Використайте його в класі Product 
# для атрибута price.

class PriceDescriptor:

    def __get__(self, instance, owner):
        return instance.__dict__["price"]

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError("Price must be positive")
        instance.__dict__["price"] = value

class ProductWithPrice:
    price = PriceDescriptor()

    def __init__(self, name: str, price: int):
        self.name = name
        self.price = price

product = ProductWithPrice("TV", 500)
print(product.price)

product.price = 700
print(product.price)

#product.price = -10

# 11. Автоматичне обрізання пробілів у рядку
# Створіть дескриптор TrimmedString, який під час запису рядка 
# автоматично видаляє зайві пробіли на початку і в кінці. 
# Використайте його для атрибутів first_name і last_name у класі Student.

class TrimmedString:

    def __init__(self, field_name: str):
        self.field_name = field_name

    def __get__(self, instance, owner):
        return instance.__dict__[self.field_name]

    def __set__(self, instance, value):
        instance.__dict__[self.field_name] = value.strip()

class Student:
    first_name = TrimmedString("first_name")
    last_name = TrimmedString("last_name")

    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

first_student: Student = Student("Andrii", "Savchenko")
print(first_student.last_name)


# 12. Заборона порожнього рядка
# Створіть дескриптор NonEmptyString, який не дозволяє записати порожній рядок. 
# Використайте його у класі Book для полів title і author.

class NonEmptyString:

    def __set_name__(self, owner, name):
        self.field_name = name

    def __set__(self, instance, value):
        value = value.strip()
        if not value:
            raise ValueError("String cannot be empty")
        instance.__dict__[self.field_name] = value
    
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.field_name]
    
    

class Book:
    title = NonEmptyString()
    author = NonEmptyString()

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author

    def __str__(self) -> str:
        return f"Книга: {self.title}, Автор: {self.author}"

book = Book(" Теплиця для помідорів ", " Микола Макаренко ")
print(book.author)
print(book)

# 13. **Банківський рахунок**
#    Створіть дескриптор для поля `balance`, який не дозволяє встановити 
#    від’ємне значення балансу. Використайте його у класі `BankAccount`.

class PositiveBalance:
    def __set_name__(self, owner, name):
        self.field_name = f"_{name}"

    def __get__(self, instance, owner):
        return getattr(instance, self.field_name)

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError(f"Значення {self.field_name} не може бути від'ємним")
        setattr(instance, self.field_name, value)


class BankAccount:
    balance = PositiveBalance()

    def __init__(self, balance):
        self.balance = balance


account = BankAccount(100)
print(account.balance)     
account.balance = 50
print(account.balance)     
#account.balance = -10


# 14. **Реєстрація користувача за email**
#    Створіть дескриптор для поля `email`, який перевіряє, 
#    що адреса містить символ `@`, доменну частину та крапку в домені. 
# Використайте його у класі `Account`.

class Email:

    def __set_name__(self, owner, name):
        self.field_name = f"_{name}"

    def __get__(self, instance, owner):
        return getattr(instance, self.field_name)
    
    def __set__(self, instance, value):
        if "@" not in value:
            raise ValueError(f"Email '{value}' повинен містити символ '@'")
        parts: list[str] = value.split("@")
        domain: str = parts[1]
        if "." not in domain:
            raise ValueError(f"Відсутня крапка після Domain name")
        setattr(instance, self.field_name, value)

class Account:

    email: Email = Email()

    def __init__(self, email: str):
        self.email = email

    def __str__(self):
        return self.email

my_mail: Account = Account("andriisavchenko@gmail.com")
#my_vife_mail: Account = Account("annasavchenko@gmailcom")

print(my_mail)


# 15. **Температура в системі “розумний дім”**
#    Створіть дескриптор для поля `temperature`, який дозволяє встановлювати температуру 
#    тільки в межах від 10 до 35 градусів. Використайте його у класі `SmartThermostat`.



    


    
    


    




    
    


