import unittest
from triangle import area, perimeter

class TriangleTestCase(unittest.TestCase):

    #Площадь
    def test_triangle_area_3_4(self):
        '''
            Параметры:
                3, 4

            Возвращаемое значение:
                6
        '''
        self.assertAlmostEqual(area(3, 4), 6.0, places=4)

    def test_triangle_area_6_8(self):
        '''
            Параметры:
                6, 8

            Возвращаемое значение:
                24
        '''
        self.assertAlmostEqual(area(6, 8), 24.0, places=4)

    def test_triangle_area_3_0(self):
        '''
            Граничный случай (нулевая высота).

            Параметры:
                3, 0

            Возвращаемое значение:
                0
        '''
        self.assertEqual(area(3, 0), 0)

    def test_triangle_area_0_4(self):
        '''
            Граничный случай (нулевое основание).

            Параметры:
                0, 4

            Возвращаемое значение:
                0
        '''
        self.assertEqual(area(0, 4), 0)

    #Периметр
    def test_triangle_perimeter_3_4_5(self):
        '''
            Параметры:
                3, 4, 5

            Возвращаемое значение:
                12
        '''
        self.assertEqual(perimeter(3, 4, 5), 12)

    def test_triangle_perimeter_6_8_10(self):
        '''
            Параметры:
                6, 8, 10

            Возвращаемое значение:
                24
        '''
        self.assertEqual(perimeter(6, 8, 10), 24)

    def test_triangle_perimeter_1_1_1(self):
        '''
            Граничный случай (равносторонний, сторона 1).

            Параметры:
                1, 1, 1

            Возвращаемое значение:
                3
        '''
        self.assertEqual(perimeter(1, 1, 1), 3)

if __name__ == "__main__":
    unittest.main()