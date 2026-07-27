# Створи список із 10 слів "Hello"

hello_list: list[str] = ["hello"] * 10
print(hello_list)

# Створи список парних чисел від 2 до 20
even_numbers: list[int] = []
for num in range(2, 21, 2):
    even_numbers.append(num)
print(even_numbers)

# Збільшити другий елемент у 2 рази
even_numbers[1] *= 2
print(even_numbers)

# Вивести суму першого і останнього елементів
print(f"Sum of first and last elements: {even_numbers[0] + even_numbers[-1]}")

# Знайти довжину найдовшого слова
# #----------
# Знайти довжину найкоротшого слова
omar_hayyam_quotes: str = """
                                Багато літ розмірковував я над життям земним.
                                Немає для мене нічого незбагненного під місяцем.
                                Мені відомо, що я нічого не знаю —
                                Ось остання правда, яку я відкрив."""

omar_hayyam_list: list[str] = omar_hayyam_quotes.split()
print(omar_hayyam_list)


longest_word: str = ""
shortest_word: str = ""

for word in omar_hayyam_list:
    if word.isalpha():
        if len(word) > len(longest_word):
            longest_word = word
        if len(word) < len(shortest_word) or shortest_word == "":
            shortest_word = word
print(f"Longest word of quotes: {longest_word}")
print(f"Shortest word of quotes: {shortest_word}")

# Створи список довжин слів
words_len_list: list[int] = []
for word in omar_hayyam_list:
    words_len_list.append(len(word))
print(f"Lengths of words of quotes: {words_len_list}")


# Порахувати загальну кількість символів у словах списку
symbols_quantity: int = 0
for word in omar_hayyam_list:
    symbols_quantity += len(word)
print(f"Total symbols in quotes: {symbols_quantity}")

for i, word in enumerate(omar_hayyam_list):
    omar_hayyam_list[i] = word*2
print(omar_hayyam_list)

# Замінити елементи з парними індексами на 0
for i in range(len(omar_hayyam_list)):
    if i % 2 == 0:
        omar_hayyam_list[i] = 0

print(omar_hayyam_list)

## Замінити кожен елемент на суму його цифр
import random

my_int_list: list[int] = []

for i in range (10):
    my_int_list.append(random.randint(11, 100))
print(my_int_list)

for i, num in enumerate(my_int_list):
    my_int_list[i] = sum(int(j) for j in str(num))

print(my_int_list)




    