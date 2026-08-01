# 1. Створи пакет mypackage з файлом __init__.py 
# та модулем greetings.py, у якому є функція hello(name). 
# Імпортуй та виклич цю функцію.
GREETING = "Привіт"


def hello(name):
    """Return a greeting message for the given name."""
    return f"{GREETING}, {name}!"


say_hello = hello


if __name__ == "__main__":
    print(hello("Andrii"))
