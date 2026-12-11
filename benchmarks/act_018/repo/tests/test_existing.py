import copy
import unittest
from implementation import missing_sequences

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[1, 2, 3], 1, 3], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = missing_sequences(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
