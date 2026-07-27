#Task 1



users_number: float = float(input("Enter a number: "))
if users_number > 100:
    print(f"{users_number} is a large number.")
else:
    print(f"{users_number} is a regular number")

#Task 2
signal_level: int = int(input("Enter the signal level (0-100): "))
if signal_level < 30:
    print(f"signal level {signal_level} is weak.")
else:   
    print(f"signal level {signal_level} is normal.")

#Task 3
users_subscription: int = int(input("Enter your subscription level : "))
if users_subscription > 10:
    print(f"active user")
else:
    print(f"regular user")

#Task 4
users_input: int = int(input("Enter a number: "))
if users_input > 0:
    if users_input % 3 == 0:
        print(f"{users_input} is positive and a multiple of 3")
    else:
        print(f"{users_input} is positive, but not a multiple of 3")
else:
    print(f"{users_input} is not positive")

#task 5
USERS_LOGIN: str = "admin"
users_login: str = input("Enter your login: ")
users_status: str = input("Enter your status (active/inactive): ")
if users_login == USERS_LOGIN:
    if users_status == "active":
        print("Access is allowed")
    else:
        print("Account blocked")
else:
    print("Invalid login")

#Task 6
purchase_amount: float = float(input("Enter the purchase amount: "))
promotional_code: bool = input("Is there a promotional code? (yes/no): ") == "yes"
if purchase_amount > 1000:
    if promotional_code:
        print(f"You get a {purchase_amount * 0.15:.2f} discount!")
    else:
        print(f"You get a {purchase_amount * 0.10:.2f} discount!")
else:    
    print("No discount available for purchases under $1000.")

#Task 7
study_hours: int = int(input("Enter the number of hours you studied: "))
print("small") if study_hours < 2 else print("normally") if 2 <= study_hours <= 5 else print("a lot")

#Task 8
subscribes_quantity: int = int(input("Enter the number of subscribers: "))
if subscribes_quantity < 100:
    print("Newcomer")
elif 100 <= subscribes_quantity < 1000:
    print("Average level")
else:
    print("Popular")

#Task 9
rating: int = int(input("Enter the rating (0-12): "))
match rating:
    case 10 | 11 | 12:        
        print("Excellent")
    case 7 | 8 | 9:
        print("Good")
    case 4 | 5 | 6:
        print("Satisfactory")  
    case _:        
        print("Unsatisfactory")

#Task 10
positive_number: int = int(input("Enter a number: "))
if positive_number > 0:
    print(f"{positive_number} is a positive number.")   
else:    
    print(f"{positive_number} is not a positive number.")

#Task 11
users_password: str = input("Enter your password: ")
if len(users_password) >= 6:
    print("OK")
else:    
    print("schort")

#Task 12
users_temperature: float = float(input("Enter the temperature in Celsius: "))
if users_temperature > 30:
    print("Hot")
else:   
    print("Normal")

#Task 13
users_height: float = float(input("Enter your height in cm: "))
if 160 <= users_height <= 180:
    print("ok")

#Task 14
student_age: int = int(input("Enter your age: "))
if 17 <= student_age <= 25:
    print("You are a student.")

#Task 15
product_weight: float = float(input("Enter the product weight in kg: "))
if 0.5 <= product_weight <= 5:
    print("Normal")

#Task 16
season_number: int = int(input("Enter the season number (1-12): "))
match season_number:
    case 1 | 2 | 12:
        print("Winter")
    case 3 | 4 | 5:
        print("Spring")
    case 6 | 7 | 8:
        print("Summer")
    case 9 | 10 | 11:
        print("Autumn")
    case _:
        print("Invalid season number. Please enter a number between 1 and 12.")

#Task 17
numbers_of_planet: int = int(input("Enter the number of planets in the solar system: "))
match numbers_of_planet:
    case 1:
        print("Mercury")
    case 2:
        print("Venus")
    case 3:
        print("Earth")  
    case 4:
        print("Mars")   
    case 5:
        print("Jupiter")
    case 6:
        print("Saturn") 
    case 7:
        print("Uranus")
    case 8:
        print("Neptune")
    case _:        
        print("Invalid number of planets. Please enter a number between 1 and 8.")

#Task 18
code_of_status: int = int(input("Enter the status code (200, 404, 500): "))
match code_of_status:
    case 200:
        print(f"the status code {code_of_status} is OK")
    case 404:
        print(f"the status code {code_of_status} is Not Found")
    case 500:
        print(f"the status code {code_of_status} is Internal Server Error")
    case _:
        print("Please enter 200, 404, or 500.")

#Task 19
users_day_of_week: int = int(input("Enter the day of the week (1-7): "))
match users_day_of_week:
    case 1 | 2:
        print("start of the week")
    case 3 | 4 | 5:
        print("middle of the week")
    case 6 | 7:
        print("end of the week")
    case _:     
        print("Invalid day of the week. Please enter a number between 1 and 7.")


#Task 20
users_grade: int = int(input("Enter your grade (0-12): "))
match users_grade:
    case 1 | 2 | 3 | 4:
        print("Unsatisfactory")
    case 5 | 6 | 7 | 8:
        print("Satisfactory")
    case 9 | 10 | 11 | 12:
        print("Good")

#Task 21
users_symbol: str = input("Enter a symbol: ")
if users_symbol in "aeiouAEIOU":
    print(f"{users_symbol} is a vowel.")
else:
    print(f"{users_symbol} is a consonant.")

#Task 22
users_order: int = int(input("Enter your order amount: "))
if users_order < 5:
    print("small order")
elif 5 <= users_order <= 15:
    print("medium order")
else:
    print("large order")

#Task 23
wi_fi_speed: int = int(input("Enter the Wi-Fi speed in Mbps: "))
if wi_fi_speed < 10:
    print("slow")
elif 10 <= wi_fi_speed <= 50:
    print("average")
else:
    print("fast")

#Task 24
users_earnings: float = float(input("Enter your earnings: "))
if users_earnings < 1000:
    print("low income")
elif 1000 <= users_earnings <= 30000:
    print("average income")
else:
    print("high income")