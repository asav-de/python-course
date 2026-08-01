import random

# 1. # Дано множину міст. Видаліть усі міста, назви яких коротші за 5 символів.

city: list[str] = ["KYIV", "lVIV", "ODESA", "KHARKIV", "DNIPRO", "ZAPORIZHZHIA"]

city_set: set[str] = set(city)
city_set -= {city for city in city_set if len(city) < 5}
print(city_set)

# 2. # Дано список слів. Створіть множину слів у нижньому регістрі.

city_lower_set: set[str] = {city.lower() for city in city}
print(city_lower_set)

# 3. # Дано список прізвищ. Створіть множину перших літер прізвищ.

last_name: list[str] = ["Shevchenko", "Boiko", "Zhazhkewich", "Wirastiyk", "Jonson"]
first_char_of_name_set: set[str] = {name[0] for name in last_name}
print(first_char_of_name_set)

# 4. # Дано список оцінок. Створіть множину оцінок, які належать діапазону від 7 до 12.

students_grades: list[int] = [random.randint(1, 12) for _ in range(10)]
grades_in_range_set: set[int] = {grade for grade in students_grades if 7 <= grade <= 12}
print(grades_in_range_set)

# 5. # Дано список рядків. Створіть множину рядків без початкових і кінцевих пробілів.

strings: list[str] = ["  Where  ", "  did  ", "  you  ", " sleep ", " last  ", " night "]
strings_set: set[str] = {s.strip() for s in strings}
print(strings_set)

# 6. # Дано список чисел. Створіть множину модулів цих чисел.

numbers: list[int] = [random.randint(-100, 100) for _ in range(10)]
print(numbers)
abs_numbers_set: set[int] = {abs(num) for num in numbers}   
print(abs_numbers_set)

# 7. # Створіть множину символів, які входять у пароль користувача.
users_password: str = "P@ssw0rd123"
users_password_set: set[str] = set(users_password)
print(users_password_set)

# 8. # Дано два рядки. Перевірте, чи є у них хоча б одна спільна літера.

first_string: str = "Hello, World!"
second_string: str = "Python Programming"
first_string_set: set[str] = set(first_string.replace(" ", ""))
second_string_set: set[str] = set(second_string.replace(" ", ""))
common_letters_set: set[str] = first_string_set & second_string_set
if common_letters_set:
    print("The lines have letters in common:", common_letters_set)

# 9. # Дано множину файлів. Видаліть файл "temp.txt", якщо він існує.
files: set[str] = {"report.docx", "data.csv", "temp.txt", "presentation.pdf"}
files.discard("temp.txt")
print(files)

# 10. # Дано множину дозволених символів і множину символів пароля. 
#     # Перевірте, чи всі символи пароля дозволені.

users_password: str = "P@ssw0rd123<>"

allowed_characters: set[str] = set("abcdefghijklmnopqrstuvwxyz0123456789@#$%^&+=")
password_characters: set[str] = {c.lower() for c in users_password}

if password_characters - allowed_characters:
    print("The password contains disallowed characters.")
else:
    print("All password characters are allowed.")


print("----------------------------------------------------------------------------")

# //Задача. Підрахувати кількість входжень кожного із значень 
arr = [12, 'hello', '12', 45, True, 12, 'false', 'hello', 'true', '12', 12] 
d = {} 

for el in arr: 
    d[el] = d.get(el, 0) +1
  
print(d)

# яке зустрічається максимальну кількість разів. 
# 
ages_list = [12,13,14,12,12,13,15] 
ages_dict = {} 

for age in ages_list: 
    ages_dict[age] = ages_dict.get(age, 0) +1

max_age = 0 
max_age_count = 0 

for age, count in ages_dict.items(): 
    if count > max_age_count: 
        max_age = age
        max_age_count = count

print(ages_dict) 
print(f'Max age count : {max_age_count}, max_age = {max_age}')