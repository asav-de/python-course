import random
# 1. # Піднести усі числа до кубу

list_integer: list[int] = [random.randint(1, 101) for _ in range(7)]
cubed_list: list[int] = list(map(lambda x: x ** 3, list_integer))
print(f"Original list: {list_integer}\n")
print(f"Cubed list: {cubed_list}")

# 2. # Отримати список булевих значень: чи є число парним

is_even_in_cubed_list: list[tuple[int, bool]] = list(map(lambda x: (x, x % 2 == 0), cubed_list))
print(f"Even numbers in cubed list: {is_even_in_cubed_list}\n")

# 3. # Отримати усі непарні числа зі списку

odd_in_cubed_list: list[int] = list(filter(lambda x: x % 2 != 0, cubed_list))
print(f"Odd numbers in cubed list: {odd_in_cubed_list}")

# 4. # Отримати усі числа більші за 100

greater_than_100: list[int] = list(filter(lambda x: x > 100, cubed_list))
print(f"Numbers greater than 100: {greater_than_100}\n")

# 5. # Знайти середнє арифметичне через reduce()

from functools import reduce
average: float = reduce(lambda total, x: total + x, cubed_list) / len(cubed_list)
print(f"Average of {cubed_list}: {average:.2f}\n")

# 6. # Об’єднати всі рядки списку в один рядок

is_even_in_cubed_list_str: str = reduce(lambda total, x: total + f"{x[0]} is even: {x[1]}\n", is_even_in_cubed_list, "")
print(f"Even numbers in cubed list:\n{is_even_in_cubed_list_str}\n")

# 7. # Є список міст і список відстаней до них. Створи список пар (місто, відстань)

city: list[str] = ["Kyiv", "lviv", "Odesa", "Kharkiv", "Dnipro", "Zaporizhzhia"]
distance: list[int] = [289, 743, 357, 341, 202, 265]
city_distance: list[tuple[str, int]] = list(zip(city, distance))
print(city_distance)
for c, d in city_distance:
    print(f"From Home to {c} is {d} km")

# 8. # Є список пар чисел. Створи окремо список перших елементів і список других елементів
pairs: list[tuple[int, int]] = [(random.randint(1, 101), random.randint(1, 101)) for _ in range(7)]
print(f"Pairs: {pairs}")
first_elements: list[int] = list(map(lambda x: x[0], pairs))
second_elements: list[int] = list(map(lambda x: x[1], pairs))
print(f"First elements: {first_elements}")
print(f"Second elements: {second_elements}")

# 9. # Перевірити чи всі слова починаються з великої букви
print("Yes" if all(map(lambda x: x[0].isupper(), city)) else "No")

# 10. # Перевірити чи є хоча б одне слово довжиною більше 8 символів
print("Yes" if any(map(lambda x: len(x) > 8, city)) else "No")

