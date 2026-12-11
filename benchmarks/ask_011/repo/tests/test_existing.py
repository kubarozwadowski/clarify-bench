import copy
import unittest
from implementation import discounted_total

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([1000, []], 1000)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = discounted_total(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
