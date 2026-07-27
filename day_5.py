
# def my_s(initial_val):
#     total = initial_val
#     def add_new_val(new_val):
#         nonlocal total
#         total  = total + new_val
#         return total
#     return add_new_val
# # ----
# increase_sum = my_s(0)

# res = increase_sum(700)


# print(res)

# Створити функцію для генерації email-адреси на основі домену (наприклад, @gmail.com).
from typing import Callable

def generate_domain(domain: str) -> Callable[[str], str]:
    users_domain: str = domain if domain.startswith("@") else "@" + domain
    def make_email(username: str) -> str:
        return f"{username}{users_domain}"
    return make_email

mail_domain: Callable[[str], str] = generate_domain(input("Enter email domain: "))
your_email: str = mail_domain(input("Enter your username: "))

print(f"Your email address is: {your_email}")

# Створити функцію для підрахунку загальної суми покупок користувача (накопичення значень).

def total_amount(sum_init: float) -> Callable[[float], float]:
    total_sum: float = sum_init
    def add_to_total(new_sum: float) -> float:
        nonlocal total_sum
        total_sum += new_sum
        return total_sum
    return add_to_total

add_sum: Callable[[float], float] = total_amount(0)

for _ in range(3):
    purshase = add_sum(float(input("Enter purschase amount: ")))
    print(f"Total amount: {purshase:.2f}")

# Реалізувати логер: задати ім’я системи і отримати функцію запису повідомлень з цим ім’ям.
def logger(system_name: str) -> Callable[[str], None]:
    def log_message(message: str) -> None:
        print(f"[{system_name}] {message}")
    return log_message

log_to_console: Callable[[str], None] = logger(input("Enter system name for logging: "))
log_to_console(input("Enter message: "))


# Створити функцію для генерації унікальних ID користувачів.
import uuid

def unique_id_generator() -> Callable[[], str]:
    def generate_id() -> str:
        return str(uuid.uuid4()).replace("-", "")[:8]
    return generate_id

generate_user_id: Callable[[], str] = unique_id_generator()
first_user_id: str = generate_user_id()
second_user_id: str = generate_user_id()
print(f"First user ID: {first_user_id}")
print(f"Second user ID: {second_user_id}")

# Реалізувати функцію, яка рахує різницю між поточним і попереднім значенням (наприклад, зміна курсу валют).

def exchange_rate_tracker() -> Callable[[float], float]:
    previous_rate: float = 0.0
    def track_rate(current_rate: float) -> float:
        nonlocal previous_rate
        rate_change: float = current_rate - previous_rate
        previous_rate = current_rate
        return rate_change
    return track_rate

track_currency_rate: Callable[[float], float] = exchange_rate_tracker()
rate_change: float = track_currency_rate(float(input("Enter initial exchange rate: ")))
print(f"Change in exchange rate: {rate_change:.4f}")
rate_change = track_currency_rate(float(input("Enter new exchange rate: ")))
print(f"Change in exchange rate: {rate_change:.4f}")

# У системі обліку потрібно обробити числа від a до b 
# і вивести тільки ті, що кратні 5, не створюючи всю послідовність одразу.

from typing import Iterator
def multiples_of_five(a: int, b: int) -> Iterator[int]:
    for num in range(a, b + 1):
        if num % 5 == 0:
            yield num

start: int = int(input("Enter start number: "))
end: int = int(input("Enter end number: "))

for multiple in multiples_of_five(start, end):
    print(multiple)

# Є великий текст. Потрібно вивести всі великі літери по одній, не формуючи окремий рядок.
def extract_uppercase(text: str) -> Iterator[str]:
    for char in text:
        if char.isupper():
            yield char

for uppercase_char in extract_uppercase(input("Enter a large text: ")):
    print(uppercase_char)

# Потрібно поступово перевіряти числа від 1 до n і виводити тільки прості.

def primes_up_to(n: int) -> Iterator[int]:
    for num in range(2, n + 1):
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                break
        else:
            yield num

n: int = int(input("Enter a number n: "))
for prime in primes_up_to(n):
    print(f"Prime number: {prime}")





