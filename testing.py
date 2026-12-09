import unittest
import rectangle
import square
import triangle
import circle
class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)
    def test_zero_mul1(self):
        res = rectangle.area(0, 10)
        self.assertEqual(res, 0)
    def test_zero_mul2(self):
        res = rectangle.area(0, 0)
        self.assertEqual(res, 0)
    def test_zero_per(self):
        res = rectangle.perimeter(10, 0)
        self.assertEqual(res, 20)
    def test_zero_per1(self):
        res = rectangle.perimeter(0, 10)
        self.assertEqual(res, 20)
    def test_zero_per2(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = rectangle.area(10, 5)
        self.assertEqual(res, 50)
    def test_square_mul1(self):
        res = rectangle.area(5, 10)
        self.assertEqual(res, 50)
    def test_per(self):
        res = rectangle.perimeter(5, 10)
        self.assertEqual(res, 30)
    def test_pereror(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("10", 5)
    def test_pereror1(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(10, "10")
class SquareTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = square.area(0)
        self.assertEqual(res, 0)
    def test_zero_per(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = square.area(10)
        self.assertEqual(res, 100)
    def test_per(self):
        res = square.perimeter(4)
        self.assertEqual(res, 16)
    def test_areaeror(self):
        with self.assertRaises(TypeError):
            square.area("5")
class TriangleTestCase(unittest.TestCase):
    def test_pereror(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("10", 2, 3)
    def test_pereror1(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(10, "2", 3)
    def test_pereror2(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(10, 2, "3")
    def test_areaeror(self):
        with self.assertRaises(TypeError):
            triangle.area(10, "3")
    def test_areaeror1(self):
        with self.assertRaises(TypeError):
            triangle.area("10", 3)
    def test_zero_mul(self):
        res = triangle.area(4, 0)
        self.assertEqual(res, 0)
    def test_zero_mul1(self):
        res = triangle.area(0, 4)
        self.assertEqual(res, 0)
    def test_zero_mul2(self):
        res = triangle.area(0, 0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = triangle.area(4, 3)
        self.assertEqual(res, 6)
    def test_square_mul1(self):
        res = triangle.area(3, 4)
        self.assertEqual(res, 6)
    def test_zero_per(self):
        res = triangle.perimeter(0, 5, 3)
        self.assertEqual(res, 8)
    def test_zero_per1(self):
        res = triangle.perimeter(4, 0, 3)
        self.assertEqual(res, 7)
    def test_zero_per2(self):
        res = triangle.perimeter(4, 5, 0)
        self.assertEqual(res, 9)
    def test_zero_per3(self):
        res = triangle.perimeter(0, 0, 3)
        self.assertEqual(res, 3)
    def test_zero_per4(self):
        res = triangle.perimeter(4, 0, 0)
        self.assertEqual(res, 4)
    def test_zero_per5(self):
        res = triangle.perimeter(0, 5, 0)
        self.assertEqual(res, 5)
    def test_zero_per6(self):
        res = triangle.perimeter(0, 0, 0)
        self.assertEqual(res, 0)
class CircleTestCase(unittest.TestCase):
    def test_pereror(self):
        with self.assertRaises(TypeError):
            circle.perimeter("10")
    def test_arearor(self):
        with self.assertRaises(TypeError):
            circle.area("10")
    def test_zero_mul(self):
        res = circle.area(0)
        self.assertEqual(res, 0)
    def test_zero_per(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = circle.area(2)
        self.assertAlmostEqual(res, 12.56637, places=5)
    def test_zero_per(self):
        res = circle.perimeter(4)
        self.assertAlmostEqual(res, 25.13274, places=5)