# 1. Дано рядок тексту. Сформувати словник з такими категоріями символів: 
# літери алфавіту, цифри, знаки пунктуації.

import string

def categorize_characters(text):
    """Categorizes characters in a string.
    
    Args:
        text (str): The input string to categorize.

    Returns:
        dict[str, list[str]]: A dictionary with keys 'letters', 'digits', 
        and 'punctuation' containing the respective characters.
    """
    categories: dict[str, list[str]] = {
        'letters': [],
        'digits': [],
        'punctuation': []
    }
    
    for char in text:
        match char:
            case _ if char.isalpha():
                categories['letters'].append(char)
            case _ if char.isdigit():
                categories['digits'].append(char)
            case _ if char in string.punctuation:
                categories['punctuation'].append(char)

    return categories

curly_braces_lie = """
                    1. Every Python developer sooner or later stares at {} and wonders — 
                    is this a dict or a set? Spoiler: an empty {} is always a dict, 
                    and Python doesn't apologize for the confusion.
                    """

result = categorize_characters(curly_braces_lie)

for category, chars in result.items():
    print(f"{category.capitalize()}: {chars}")


# 2. Дано рядок  тексту. Сформувати словник з такими категоріям 
# символів: голосні літери, приголосні літери, інші літери. 
# Визначити, яких символів найменше.


def categorize_chars(text):
    """Categorize text characters into vowels, consonants, and others.

    Args:
        text (str): Text whose characters should be categorized.

    Returns:
        dict: A dictionary with four keys:
        'vowels' contains vowel letters, 'consonants' contains consonant
        letters, 'others' contains digits and punctuation marks, and
        'minimum' contains the shortest category name with its length.
    """

    categories = {
        'vowels': [],
        'consonants': [],
        'others': [],
        'minimum': {}
    }
    for char in text:
        if char.isalpha():
            if char.lower() in 'aeiou':
                categories['vowels'].append(char)
            else:
                categories['consonants'].append(char)
        elif char.isdigit():
            categories['others'].append(char)
        elif char in string.punctuation:
            categories['others'].append(char)
    
    shortest = min(['vowels', 'consonants', 'others'],key=lambda k: len(categories[k]))

    min_len = len(categories[shortest])

    categories['minimum'] = {shortest: min_len}

    return categories

result = categorize_chars(curly_braces_lie)

for category, chars in result.items():
    print(f"{category.capitalize()}: {chars}")


# 3. # Використайте dict.fromkeys() для створення словника 
# з ключами від 'a' до 'e' та значенням 0.

my_dict: dict[str, int] = dict.fromkeys("abcde", 0)
print(my_dict)

# 4. Створіть словник, де ключі – числа від 1 до 10, а значення – "парне" або "непарне".

d: dict[int, str] = {num: "even" if num % 2 == 0 else "odd" for num in range(1,11)}

print(d)

# 5. Виведіть окремо всі ключі, всі значення та всі пари словника.

for key in my_dict.keys():
    print(f"Only key from my_dict : {key}")
for value in my_dict.values():
    print(f"Only value from my_dict: {value}")
for key, value in my_dict.items():
    print(f"Key : {key} Value : {value}")

# 6. Створіть порожній словник і додайте до нього 3 пари ключ-значення по одній.

three_pairs: dict[str:any] = {}
key: str = ""
value: any = None
for num in range(0, 3):
    key = input("Enter the key : ").strip()
    value = input("Enter the value :").strip()
    three_pairs[key] = value

print(three_pairs)

# 7. TСтворіть словник підрахунку літер у рядку "hello world" за допомогою setdefault().

hello_count: dict[str, int] = {}

for char in "Hello World".replace(" ", ""):
    hello_count.setdefault(char, 0)
    hello_count[char] += 1

print(hello_count)

# 8. Об’єднайте два словники d1 = {"a": 1, "b": 2} та d2 = {"c": 3, "d": 4} за допомогою оператора |.

d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}

d3 = d1 | d2
print(d3)

# 9. Відсортуйте словник {"banana": 3, "apple": 1, "cherry": 2} за ключами та за значеннями.

my_fruit: dict[str, int] = {"banana": 3, "apple": 1, "cherry": 2}

sorted_by_keys = dict(sorted(my_fruit.items()))
sorted_by_values = dict(sorted(my_fruit.items(), key=lambda item: item[1]))

# 10. Напишіть програму підрахунку частоти слів у тексті. Виведіть топ-5 найчастіших слів.

my_text: str = """
                    1. Every Python developer sooner or later stares at {} and wonders -
                    is this a dict or a set? Spoiler: an empty {} is always a dict, 
                    and Python doesn't apologize for the confusion.
                    """

def word_counter_dict(text: str) -> dict[str, int]:
    """Count the frequency of each word in a text.

    The function removes punctuation by replacing punctuation marks with
    spaces, converts all words to lowercase, and then counts how many times
    each word appears.

    Args:
        text (str): The text whose words should be counted.

    Returns:
        dict[str, int]: A dictionary where keys are words and values are their
        occurrence counts.
    """

    result: dict[str, int] = {}

    for symbol in string.punctuation:
        text = text.replace(symbol, " ")

    for word in text.lower().split():
        result.setdefault(word, 0)
        result[word] += 1

    return result

print(word_counter_dict(my_text))

words_count = word_counter_dict(my_text)
word_pairs = words_count.items()
sorted_words = sorted(word_pairs, key=lambda item: item[1], reverse=True)
top_5_words = sorted_words[:5]

print(top_5_words)

    

    


