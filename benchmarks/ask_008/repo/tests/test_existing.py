import copy
import unittest
from implementation import expired_records

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 100], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = expired_records(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
