import unittest
import math
from circle import area, perimeter

class CircleTestCase(unittest.TestCase):

    #Площадь
    def test_circle_area_5(self):
        '''
            Параметры:
                5

            Возвращаемое значение:
                π·5² ≈ 78.5398
        '''
        self.assertAlmostEqual(area(5), 78.5398, places=4)

    def test_circle_area_1(self):
        '''
            Параметры:
                1

            Возвращаемое значение:
                π ≈ 3.1416
        '''
        self.assertAlmostEqual(area(1), 3.1416, places=4)

    def test_circle_area_0(self):
        '''
            Граничный случай (нулевой радиус).

            Параметры:
                0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(area(0), 0)

    #Периметр
    def test_circle_perimeter_5(self):
        '''
            Параметры:
                5

            Возвращаемое значение:
                2π·5 ≈ 31.4159
        '''
        self.assertAlmostEqual(perimeter(5), 31.4159, places=4)

    def test_circle_perimeter_1(self):
        '''
            Параметры:
                1

            Возвращаемое значение:
                2π ≈ 6.2832
        '''
        self.assertAlmostEqual(perimeter(1), 6.2832, places=4)

    def test_circle_perimeter_0(self):
        '''
            Граничный случай (нулевой радиус).

            Параметры:
                0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(perimeter(0), 0)

    # Исключения
    def test_circle_area_wrong_type(self):
        '''
            Некорректный ввод (радиус передан строкой).

            Параметры: 
                abc
            Возвращаемое значение:
                TypeError
        '''
        with self.assertRaises(TypeError):
            area("abc")

def test_circle_area_negative_value_1(self):
        '''
            Некорректный ввод (радиус отрицательный).

            Параметры:
                -1
            Возвращаемое значение:
                Error
        '''
        with self.assertRaises(ValueError):
            area(-1)

if __name__ == "__main__":
    unittest.main()