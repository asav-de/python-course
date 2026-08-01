# 3. У файлі __init__.py пакета mypackage зроби експорт функцій hello та add,
# щоб їх можна було імпортувати напряму: from mypackage import hello, add.

from .greetings import hello
from .math_tools import add

__all__ = ["hello", "add"]
