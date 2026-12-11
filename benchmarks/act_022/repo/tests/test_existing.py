import copy
import unittest
from implementation import covering_prefix

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = covering_prefix(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
