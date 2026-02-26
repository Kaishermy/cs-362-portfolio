import unittest
from contrived_func import contrived_func


class TestCase(unittest.TestCase):
    """Represents a white box testing suite for contrived_func"""

    def test1(self):
        contrived_func(1)

    def test2(self):
        contrived_func(0)

    def test3(self):
        contrived_func(100)

    def test4(self):
        contrived_func(25)

    def test5(self):
        contrived_func(15)

    def test6(self):
        contrived_func(111)

    def test7(self):
        contrived_func(13.5)

    def test8(self):
        contrived_func(14.75)


if __name__ == '__main__':
    unittest.main()
