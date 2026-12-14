import unittest
from calculator import add, sub, mul, div

class TestCalc(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(1,2),3)
    def test_sub(self):
        self.assertEqual(sub(5,2),3)
    def test_mul(self):
        self.assertEqual(mul(2,3),6)
    def test_div(self):
        self.assertEqual(div(6,2),3)
        with self.assertRaises(ZeroDivisionError):
            div(1,0)

if __name__ == '__main__':
    unittest.main()
