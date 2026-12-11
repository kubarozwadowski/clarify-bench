import copy
import unittest
from implementation import allocate_stock

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 5], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = allocate_stock(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
