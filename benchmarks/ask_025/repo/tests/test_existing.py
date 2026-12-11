import copy
import unittest
from implementation import customer_export

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = customer_export(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
