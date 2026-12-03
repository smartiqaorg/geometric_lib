import unittest
from rectangle import area, perimeter

class RectangleTestCase(unittest.TestCase):

    #Площадь
    def test_rectangle_area_10_5(self):
        '''
            Параметры:
                10, 5

            Возвращаемое значение:
                50
        '''
        self.assertEqual(area(10, 5), 50)

    def test_rectangle_area_7_3(self):
        '''
            Параметры:
                7, 3

            Возвращаемое значение:
                21
        '''
        self.assertEqual(area(7, 3), 21)

    def test_rectangle_area_10_0(self):
        '''
            Граничный случай (нулевая сторона).

            Параметры:
                10, 0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(area(10, 0), 0)

    def test_rectangle_area_10_10(self):
        '''
            Граничный случай (равные стороны).

            Параметры:
                10, 10

            Возвращаемое значение:
                100
        '''
        self.assertEqual(area(10, 10), 100)

    #Периметр
    def test_rectangle_perimeter_10_5(self):
        '''
            Параметры:
                10, 5

            Возвращаемое значение:
                30
        '''
        self.assertEqual(perimeter(10, 5), 30)

    def test_rectangle_perimeter_7_3(self):
        '''
            Параметры:
                7, 3

            Возвращаемое значение:
                20
        '''
        self.assertEqual(perimeter(7, 3), 20)

    def test_rectangle_perimeter_10_0(self):
        '''
            Граничный случай (нулевая сторона).

            Параметры:
                10, 0

            Возвращаемое значение:
                20
        '''
        self.assertEqual(perimeter(10, 0), 20)

    def test_rectangle_perimeter_10_10(self):
        '''
            Граничный случай (равные стороны).

            Параметры:
                10, 10

            Возвращаемое значение:
                40
        '''
        self.assertEqual(perimeter(10, 10), 40)

if __name__ == "__main__":
    unittest.main()