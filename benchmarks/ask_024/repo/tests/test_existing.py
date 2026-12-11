import copy
import unittest
from implementation import cancellation_fee

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([0, 90], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = cancellation_fee(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
