import copy
import unittest
from implementation import late_fee

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([0, 500], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = late_fee(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
