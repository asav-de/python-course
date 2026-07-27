import math
import random

#Task: 0
a: int = 2
b: int = 6
c: int = 3
S1: int = a + 12 + b
print(f" S1 = {S1}")

S2: float = math.sqrt(a + b / (2 * a))
print(f" S2 = {S2:.2f}")

S3: float = ((a + b) * c) ** (1/3)
print(f" S3 = {S3:.2f}")

S4: float = math.sin(a / (-b))
print(f" S4 = {S4:.2f}")


#Task: 1
sum_a_b: float = a + b
product: float = a * b
quotient: float = a / b

print(f" Sum =  {sum_a_b} \n Product = {product} \n Quotient = {quotient:.2f}")

#Task: 2
birth_year: int = int(input("Enter your birth year: "))
current_year: int = 2026

your_age: int = current_year - birth_year
print(f"Your age in {current_year} will be: {your_age}")

#Task: 3
product_price: float = 10.00
product_quantity: int = 5

total_cost: float = product_price * product_quantity
vat: float = total_cost * 0.05

print(f"Total cost: {total_cost:.2f} \nVAT (5%): {vat:.2f}")

#Task: 4
length_cm: float = 150.0
length_m: float = length_cm / 100
length_km: float = length_cm / 100000

print(f"""Length in centimeters: {length_cm:.2f} cm
Length in meters: {length_m:.2f} m
Length in kilometers: {length_km:.5f} km""")

#Task: 5
seconds: int = random.randint(1, 86400)
hours: int = seconds // 3600
minutes: int = (seconds % 3600) // 60



print(f"""{seconds} seconds is equal to:
{hours} hours {minutes} minutes
""")

#Task: 6
RECEIPT_NAME: str = "ATB MARKET"
RECEIPT_WIDTH: int = 40
RECEIPT_BORDER: str = "|" * RECEIPT_WIDTH
RECEIPT_SEPARATOR: str = "-" * RECEIPT_WIDTH

apple_price: float = float(input("Enter the price of one apple: "))
apple_quantity: int = int(input("Enter the number of apples: "))
apple_total: float = apple_price * apple_quantity

banana_price: float = float(input("Enter the price of one banana: "))
banana_quantity: int = int(input("Enter the number of bananas: "))     
banana_total: float = banana_price * banana_quantity 

bread_price: float = float(input("Enter the price of one bread: "))
bread_quantity: int = int(input("Enter the number of breads: "))
bread_total: float = bread_price * bread_quantity

print(f"""\n{RECEIPT_NAME:^{RECEIPT_WIDTH}}
{RECEIPT_SEPARATOR}
Item           Quantity           Price\n
apple:         {apple_quantity:<10}         ${apple_price:.2f}
banana:        {banana_quantity:<10}         ${banana_price:.2f}
bread:         {bread_quantity:<10}         ${bread_price:.2f}
{RECEIPT_SEPARATOR}
Total:                            ${apple_total + banana_total + bread_total:.2f}
{RECEIPT_BORDER}""")

#task: 7
vocation_months: int = random.randint(1, 12)
vocation_days: int = random.randint(1, 30)

print(f"The vacation starts on the {vocation_days}th of {vocation_months} month.")

#Task: 8

passenger_quantity: int = int(input("Enter the quantity of passengers: "))
passenger_sandwiches: int = passenger_quantity * 2
passenger_drinks: int = passenger_quantity * 3

sandwiches_total: int = passenger_sandwiches * passenger_quantity
drinks_total: int = passenger_drinks * passenger_quantity

bus_capacity: int = 40
buses_needed: int = math.ceil(passenger_quantity / bus_capacity) 

print(f"""For {passenger_quantity} passengers, you will need:
- {passenger_sandwiches} sandwiches
- {passenger_drinks} drinks
- {buses_needed} buses""")
