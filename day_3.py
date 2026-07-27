import random

#Task: 1
limit_value: int = int(input("Enter a limit value: "))
while limit_value > 0:
    random_number: int = random.randint(1, 100)
    print(f"* {random_number}")
    limit_value -= 1


#Task: 2
p_quantity: int = int(input("Enter the number of paragraphs to display: "))
for i in range(1, p_quantity + 1):
    print(f"<h{i}> Title {i} </h{i}>")
    for j in range(1, i+1):
        print(f"<p> Chapter {i} in Paragraph {j} </p>")
print("<hr>")


#Task: 3
secret_number: int = int(input("Enter a secret number: "))
for i in range(3):
    guess: int = random.randint(1, secret_number)
    if guess == secret_number:
        print(f"Congratulations! You guessed the secret number: {secret_number}")
        break
else:
    print(f"Sorry, secret number was: {secret_number}")


#Task: 4
secret_number: int = int(input("Enter a secret number: "))
while True:
    guess: int = random.randint(1, secret_number)
    answer: bool = input(f"It's {guess}, did i guess? (y/n): ").strip().lower() == "y"
    if answer:
        print(f"Yahooo! Secret number is: {secret_number}")
        break


#Task: 5
start_number: int = int(input("Enter a start number: "))
end_number: int = int(input("Enter an end number: "))
result: int = 0
for i in range(start_number, end_number + 1):
    if i % 2 != 0:
        result += i
print(f"The sum of odd numbers between {start_number} and {end_number} is: {result}")


#Task: 6


start_number: int = int(input("Enter a start number: "))
end_number: int = int(input("Enter an end number: "))
result: int = 0
counter: int = 0

for i in range(start_number, end_number + 1):
    if i % 2 != 0:
        result += i
        counter += 1
        if counter == 5:
            break
        
print(f"The sum of odd numbers between {start_number} and {end_number} is: {result}")

Task: 7

winning_str: str = ""
for i in range(5):
    for i in range(3):
        winning_number: int = int(input("Enter a winning number between 1 and 4: "))
        winning_str += str(winning_number)
    match winning_str:
        case "111":
            print(f"Congratulations! Win number is {winning_str}. You won 100UAH")
        case "222":
            print(f"Congratulations! Win number is {winning_str}. You won 200UAH")
        case "333":
            print(f"Congratulations! Win number is {winning_str}. You won 500UAH")
        case "444":
            print(f"Congratulations! Win number is {winning_str}. You won 1000UAH")
        case _:
            print(f"Sorry, win number is {winning_str} wrong. Try again!")
    winning_str = ""
            

Task: 8
products_sun: int = random.randint(1, 10000)
payment: int = 0
print(f"Total sum of products: {products_sun}. Make a payment please.")
while True:
    payment += int(input("Enter a payment amount: "))
    if payment < products_sun:
        print(f"Payment is not enough. Remaining amount: {products_sun - payment}")
    elif payment > products_sun:
        print(f"Payment is more than the total sum. Change to return: {payment - products_sun}")
        break
    else:
        print("Payment is exact. Thank you for your purchase!")
        break

Task: 9
general_temperature: float = 0
for i in range(1, 5):
    general_temperature += float(input(f"Enter the general temperature for season {i}: "))
print(f"The average temperature for the year is: {general_temperature / 4}")

Task: 10
weeks_of_period: int = int(input("Enter the number of weeks in the period: "))
profit_day: int = 0
total_profit: int = 0
for i in range(1, weeks_of_period + 1):
    for j in range(7):
        profit_day += random.randint(0, 10000)
    total_profit += profit_day
    print(f"The total profit for the week {i} is: {profit_day}")
    profit_day = 0
print(f"The total profit for the period is: {total_profit}")

Task: 11
while True:
    users_input: str = input(""" 
                    Select a menu item:
                         
                         1. "Hello"
                         2. "Wait 
                         3. "Goodbye
                         4. "Exit" \n""").strip().lower()
    match users_input:
        case "1" | "hello":
            print("Hello")
        case "2" | "wait":
            print("Wait")
        case "3" | "goodbye":
            print("Goodbye")
        case "4" | "exit":
            print("Exiting the program. Goodbye!")
            break
        case _:
            print("Invalid selection. Please try again.")

Task: 12

MENU: str = """
                    1. Initialize
                    2. Add 2
                    3. Add 3
                    4. Subtract 2
                    5. Subtract 3
                    6. Show sum
                    7. Exit \n"""

while True:
    print(MENU)
    users_input: str = input("Select a menu item: ").strip().lower()
    match users_input:
        case "1" | "initialize":
            sum_value: int = 0
            print("Sum initialized to 0.")
        case "2" | "add 2":
            sum_value += 2
            print(f"Added 2.")
        case "3" | "add 3":
            sum_value += 3
            print(f"Added 3.")
        case "4" | "subtract 2":
            sum_value -= 2
            print(f"Subtracted 2.")
        case "5" | "subtract 3":
            sum_value -= 3
            print(f"Subtracted 3.")
        case "6" | "show sum":
            print(f"The current sum is: {sum_value}")
        case "7" | "exit":
            print("Exiting the program. Goodbye!")
            break
        case _:
            print("Invalid selection. Please try again.")


task: 13
first_largest: float = float('-inf')
second_largest: float = float('-inf')
flag: int = 6
users_num: int = 0
while flag > 5:
    users_num = int(input("Enter the number: "))
    if users_num > first_largest: 
        second_largest = first_largest
        first_largest = users_num
    elif users_num > second_largest:
        second_largest = users_num
    flag = first_largest - second_largest
print(f"first large number: {first_largest}, second large number: {second_largest}")

Task: 14
number_of_visitors: int = 0
age_of_visitors: int = 0
youngest_visitor: int = 90
oldest_visitor: int = 15
middle_age: float = 0

for i in range(7):
    number_of_visitors = random.randint(0, 100)
    if number_of_visitors == 0:
        break
    for j in range(number_of_visitors):
        age_of_visitors = random.randint(15, 90)
        #print(f"Age of visitor {j + 1}: {age_of_visitors} years")
        if age_of_visitors > oldest_visitor:
            oldest_visitor = age_of_visitors
        elif age_of_visitors < youngest_visitor:
            youngest_visitor = age_of_visitors
        middle_age += age_of_visitors
    middle_age /= number_of_visitors
    print(f"""
          Day {i + 1}: Number of visitors: {number_of_visitors}, 
          Youngest visitor: {youngest_visitor}, Oldest visitor: {oldest_visitor}, 
          Average age: {middle_age:.2f}""")
    youngest_visitor = 90
    oldest_visitor = 15
    middle_age = 0

#Task: 15
PAUSE: int = 15
start_time: float = 8 * 60 
lessions_duration: int = int(input("Enter the duration of a lesson in minutes: "))
lessions_quantity: int = int(input("Enter the number of lessons: "))

for i in range(1, lessions_quantity + 1):
        
        start_hours = start_time // 60
        start_minutes = start_time % 60
        end_time = start_time + lessions_duration
        end_hours = end_time // 60
        end_minutes = end_time % 60
        print(f"""
                lession {i} starts at {start_hours:02.0f}:{start_minutes:02.0f}
                end time at {end_hours:02.0f}:{end_minutes:02.0f}""")
        start_time = end_time + PAUSE
        


