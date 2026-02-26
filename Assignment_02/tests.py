import unittest
from check_pwd import check_pwd

class TestCase(unittest.TestCase):

    def test1(self):
        self.assertFalse(check_pwd(""))

    def test2(self):
        self.assertFalse(check_pwd("aA1!aaa"))

    def test3(self):
        self.assertFalse(check_pwd("aA1!aa"))

    def test4(self):
        self.assertFalse(check_pwd("aA1!aaaaaaaaaaaaaaaaa"))

    def test5(self):
        self.assertFalse(check_pwd("aA1!aaaaaaaaaaaaaaaaaa"))

    def test6(self):
        self.assertFalse(check_pwd("A1!AAAAAAAAAAAA"))

    def test7(self):
        self.assertFalse(check_pwd("a1!aaaaaaaaaaaa"))

    def test8(self):
        self.assertFalse(check_pwd("aA!aaaaaaaaaaaa"))

    def test9(self):
        self.assertFalse(check_pwd("aA1aaaaaaaaaaaa"))

if __name__ == '__main__':
    unittest.main()
