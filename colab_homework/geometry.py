# 4. Створи модуль geometry.py з функціями circle_area(r) 
# та rectangle_area(a, b). Використай math.pi для обчислення площі кола.

from math import pi

def circle_area(r) -> float:
    """Return the area of a circle by its radius."""
    return pi * r ** 2


def rectangle_area(a, b) -> float:
    """Return the area of a rectangle by its sides."""
    return a * b
