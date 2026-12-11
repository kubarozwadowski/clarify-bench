import copy
import unittest
from implementation import refund_total

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 100, []], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = refund_total(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
