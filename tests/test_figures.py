import unittest
import math

from geometric_lib import circle, rectangle, square, triangle

class TestCircle(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), math.pi * 9)
    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), math.pi * 10)
    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)
    def test_perimeter_float(self):
        self.assertAlmostEqual(circle.perimeter(2.5), math.pi * 5)
    def test_area_zero(self):
        with self.assertRaises(ValueError):
            circle.area(0)
    def test_perimeter_zero(self):
        with self.assertRaises(ValueError):
            circle.perimeter(0)
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-3)
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)
    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("3")
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            circle.perimeter("5")
    def test_area_none(self):
        with self.assertRaises(TypeError):
            circle.area(None)
    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            circle.perimeter(None)

class TestRectangle(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(5, 4), 20)
    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(6, 10), 32)
    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4), 10)
    def test_perimeter_float(self):
        self.assertAlmostEqual(rectangle.perimeter(2.5, 4), 13)
    def test_area_zero(self):
        with self.assertRaises(ValueError):
            rectangle.area(0, 4)
    def test_perimeter_zero(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(5, 0)
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(5, -4)
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-6, 10)
    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("5", 4)
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(5, "4")
    def test_area_none(self):
        with self.assertRaises(TypeError):
            rectangle.area(None, 4)
    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(5, None)

class TestSquare(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(8), 64)
    def test_perimeter(self):
        self.assertEqual(square.perimeter(10), 40)
    def test_area_float(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)
    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(2.5), 10)
    def test_area_zero(self):
        with self.assertRaises(ValueError):
            square.area(0)
    def test_perimeter_zero(self):
        with self.assertRaises(ValueError):
            square.perimeter(0)
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-8)
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-10)
    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("8")
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("10")
    def test_area_none(self):
        with self.assertRaises(TypeError):
            square.area(None)
    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            square.perimeter(None)

class TestTriangle(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(3, 5), 7.5)
    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 5, 7), 15)
    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(2.5, 4), 5)
    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(2.5, 4, 3.5), 10)
    def test_area_zero(self):
        with self.assertRaises(ValueError):
            triangle.area(0, 5)
    def test_perimeter_zero(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(3, 5, 0)
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(3, -5)
    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(3, 5, -7)
    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("3", 5)
    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, "5", 7)
    def test_area_none(self):
        with self.assertRaises(TypeError):
            triangle.area(None, 5)
    def test_perimeter_none(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, 5, None)
    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)