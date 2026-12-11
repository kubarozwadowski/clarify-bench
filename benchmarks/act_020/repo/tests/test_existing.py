import copy
import unittest
from implementation import coalesce_segments

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = coalesce_segments(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
