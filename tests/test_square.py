import unittest
from square import area, perimeter

class SquareTestCase(unittest.TestCase):

    #Площадь
    def test_square_area_10(self):
        '''
            Параметры:
                10

            Возвращаемое значение:
                100
        '''
        self.assertEqual(area(10), 100)

    def test_square_area_2_5(self):
        '''
            Параметры:
                2.5

            Возвращаемое значение:
                6.25
        '''
        self.assertAlmostEqual(area(2.5), 6.25, places=4)

    def test_square_area_0(self):
        '''
            Граничный случай (сторона 0).

            Параметры:
                0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(area(0), 0)

    def test_square_area_1(self):
        '''
            Граничный случай (единичный квадрат).

            Параметры:
                1

            Возвращаемое значение:
                1
        '''
        self.assertEqual(area(1), 1)

    #Периметр
    def test_square_perimeter_10(self):
        '''
            Параметры:
                10

            Возвращаемое значение:
                40
        '''
        self.assertEqual(perimeter(10), 40)

    def test_square_perimeter_2_5(self):
        '''
            Параметры:
                2.5

            Возвращаемое значение:
                10
        '''
        self.assertAlmostEqual(perimeter(2.5), 10.0, places=4)

    def test_square_perimeter_0(self):
        '''
            Граничный случай (сторона 0).

            Параметры:
                0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(perimeter(0), 0)

    def test_square_perimeter_1(self):
        '''
            Граничный случай (единичный квадрат).

            Параметры:
                1

            Возвращаемое значение:
                4
        '''
        self.assertEqual(perimeter(1), 4)

if __name__ == "__main__":
    unittest.main()