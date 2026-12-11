import copy
import unittest
from implementation import display_amount

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([125, 'USD'], '1.25')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = display_amount(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
