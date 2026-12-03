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
        self.assertAlmostEqual(area(5), math.pi * 25, places=4)

    def test_circle_area_1(self):
        '''
            Параметры:
                1

            Возвращаемое значение:
                π ≈ 3.1416
        '''
        self.assertAlmostEqual(area(1), math.pi, places=4)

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
        self.assertAlmostEqual(perimeter(5), 2 * math.pi * 5, places=4)

    def test_circle_perimeter_1(self):
        '''
            Параметры:
                1

            Возвращаемое значение:
                2π ≈ 6.2832
        '''
        self.assertAlmostEqual(perimeter(1), 2 * math.pi, places=4)

    def test_circle_perimeter_0(self):
        '''
            Граничный случай (нулевой радиус).

            Параметры:
                0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(perimeter(0), 0)

if __name__ == "__main__":
    unittest.main()