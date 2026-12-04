import math


def area(r):
    """
    Площадь круга по радиусу r.
    Формула: S = π * r * r
    Пример: area(2) -> π * 2 * 2 = 12.566370614359172
    """
    return math.pi * r * r


def perimeter(r):
    """
    Длина окружности по радиусу r.
    Формула: P = 2 * π * r
    Пример: perimeter(1) -> 2 * π * 1 = 6.283185307179586
    """
    return 2 * math.pi * r
