import copy
import unittest
from implementation import visible_resources

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 't', 0], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = visible_resources(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
