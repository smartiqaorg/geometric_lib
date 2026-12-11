import math
import unittest

import square 
import circle
import rectangle
import triangle

class testCircle(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)
    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)
    def test_area_negative(self):
        self.assertAlmostEqual(circle.area(-3), 9 * math.pi)
    def test_perimeter_negative(self):
        self.assertAlmostEqual(circle.perimeter(-5), -10 * math.pi)

class testRectangle(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(rectangle.area(5,4), 5 * 4)
    def test_perimeter(self):
        self.assertAlmostEqual(rectangle.perimeter(6,10), 2*(6+10))
    def test_area_negative(self):
        self.assertAlmostEqual(rectangle.area(5,-4), 5 * -4)
    def test_perimeter_negative(self):
        self.assertAlmostEqual(rectangle.perimeter(-6,10), 2*(-6+10))

class testSquare(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(square.area(8), 8 * 8)
    def test_perimeter(self):
        self.assertAlmostEqual(square.perimeter(10), 4*10)
    def test_area_negative(self):
        self.assertAlmostEqual(square.area(-8), -8 * (-8))
    def test_perimeter_negative(self):
        self.assertAlmostEqual(square.perimeter(-10), 4*(-10))

class testTriangle(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(triangle.area(3,5), 3 * 5 / 2)
    def test_perimeter(self):
        self.assertAlmostEqual(triangle.perimeter(3,5,7), 3 + 5 + 7)
    def test_area_negative(self):
        self.assertAlmostEqual(triangle.area(3,-5), 3 * (-5) / 2)
    def test_perimeter_negative(self):
        self.assertAlmostEqual(triangle.perimeter(3,5,-7), 3 + 5 - 7)
