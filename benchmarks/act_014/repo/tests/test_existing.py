import copy
import unittest
from implementation import available_spans

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0, 10], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = available_spans(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
