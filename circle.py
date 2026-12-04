import math


def area(r):
    """
    Площадь круга по радиусу r.
    Пример: area(2) -> 12.566370614359172
    """
    return math.pi * r * r


def perimeter(r):
    """
    Длина окружности по радиусу r.
    Пример: perimeter(1) -> 6.283185307179586
    """
    return 2 * math.pi * r
