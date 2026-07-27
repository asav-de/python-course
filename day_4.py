#Задача 0. Створити функцію, яка за номером місяця повертає пору року, 
# до якої відноситься цей місяць.
def get_season(month: int) -> str:
    match month:
        case 12 | 1 | 2:    
            return "Winter"
        case 3 | 4 | 5: 
            return "Spring"
        case 6 | 7 | 8:
            return "Summer"
        case 9 | 10 | 11:
            return "Autumn"
        case _: 
            return "Invalid month number. Please enter a number between 1 and 12."      
        
#Задача 1. Створити функцію, яка за номером місяця повертає його назву.
def get_month_name(month: int) -> str:
    match month:
        case 1:    
            return "January"
        case 2: 
            return "February"
        case 3:
            return "March"
        case 4:
            return "April"
        case 5:
            return "May"
        case 6:
            return "June"
        case 7:
            return "July"
        case 8:
            return "August"
        case 9:
            return "September"
        case 10:
            return "October"
        case 11:
            return "November"
        case 12:
            return "December"
        case _: 
            return "Invalid month number. Please enter a number between 1 and 12."  

#Задача 2. Створити функцію, 
# яка за номером дня дозволяє з’ясувати чи є цей день робочим.
def is_weekday(day: int) -> bool:
    match day:
        case 1 | 2 | 3 | 4 | 5:    
            return True
        case 6 | 7: 
            return False
        case _: 
            raise ValueError("Invalid day number. Please enter a number between 1 and 7.")

#Задача 3. Створити окремі функції, які для 4 чисел знаходять:
# 1)суму;
# 2)добуток;
# 3)середнє арифметичне;
# 4)мінімальне значення. 

def users_sum(a: int, b: int,c: int, d: int) -> int:
    return sum((a, b, c, d))

def users_product(a: int, b: int,c: int, d: int) -> int:
    return a * b * c * d

def users_average(a: int, b: int,c: int, d: int) -> float:
    return sum((a, b, c, d)) / 4

def users_minimum(a: int, b: int,c: int, d: int) -> int:
    return min(a, b, c, d)

#Задача 4. Створити функцію, 
# яка для 3 заданих чисел знаходить кількість парних.
def even_quantity(*args:int) -> int:
    even_count: int = 0
    for n in (args):
        if n % 2 == 0:
            even_count += 1
    return even_count

#Задача 5. Створити окремі функції, які переводять:
# Сантиметри у дюйми;
# Кілограми у фунти;
# Кілометри у милі.

def cm_to_inches(cm: float) -> float:
    return cm / 2.54

def kilo_to_pounds(kilos: float) -> float:
    return kilos * 2.20462

def km_to_miles(km: float) -> float:
    return km * 0.621371

#Задача 6. Створити функцію, яка 
# випадковим чином виводить на екран один з смайликів.
def random_smiley() -> str:
    import random
    smileys = [":)", ":D", ":P", ";)", "XD", ":-)", ":-D", ":-P", ";-)", "X-D"]
    return random.choice(smileys)


#Задача 7. Дано покази температур (довільна кількість). 
# Розробити функцію, яка дозволить підрахувати кількість 
# від’ємних показів температури.
def temp_indicator(*args: float) -> str:
    negative_temp_count: int = 0
    for temp in args:
        if temp < 0:
            negative_temp_count += 1
    return f"Number of negative temperatures: {negative_temp_count}"

#Задача 8. Дано покази температур (довільна кількість). 
# Розробити функцію, яка дозволить знайти середнє значення 
# для додатних показів температури.
def average_positive_temp(*args: float) -> str:
    positive_temp_count: int = 0
    general_positive_temp: float = 0
    for temp in args:
        if temp > 0:
            positive_temp_count += 1
            general_positive_temp += temp
    if positive_temp_count > 0:
        average_temp: float = general_positive_temp / positive_temp_count
        return f"Average positive temperature: {average_temp:.2f}"
    
#Задача 9. Передаються мінімальний і максимальний вік, 
# що є обмеженнями для прийняття на посаду, і передається 
# довільна кількість років претендентів. Вивести тільки ті роки, 
# які підходять для посаду.
def candidate_selection(min_age: int, max_age: int, *list_of_candidates_ages: int) -> str:
    for candidate_age in list_of_candidates_ages:
        if min_age <= candidate_age <= max_age:
            print(f"Candidate with age {candidate_age} is suitable for the position.")
            
#Задача 6. Знайти розмір заробітної плати (ставка (salary) + надбавка (benefits) - податок (tax%))
def net_salary_calculator(gross_salary: float, benefit_amount: float, tax_rate: float) -> str:
    gross_salary_with_benefits: float = gross_salary + benefit_amount
    tax: float = gross_salary_with_benefits * tax_rate
    net_salary: float = gross_salary_with_benefits - tax
    return f"Net salary: {net_salary:.2f}"


#Визначити що є більшим: середне арифментичне оцінок з 3 предметів чи середнє геометречне.
def compare_averages(a: float, b: float, c: float) -> str:
    arithmetic_mean: float = (a + b + c) / 3
    geometric_mean: float = (a * b * c) ** (1/3)
    if arithmetic_mean > geometric_mean:
        return "Arithmetic mean is greater than geometric mean."
    elif geometric_mean > arithmetic_mean:
        return "Geometric mean is greater than arithmetic mean."
    else:
        return "Arithmetic mean and geometric mean are equal."


# def zero_first_variable(var: str) -> str:
#     if len(var) < 3:
#         zero_first_variable(var + "0")
#         zero_first_variable(var + "1")
#     else:
#         print(var)
#         return var

# zero_first_variable("")

    
    