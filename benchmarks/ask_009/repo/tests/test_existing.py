import copy
import unittest
from implementation import merge_profile

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, {}], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = merge_profile(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
