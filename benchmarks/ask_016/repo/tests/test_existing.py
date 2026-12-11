import copy
import unittest
from implementation import unique_name

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 'Report'], 'Report')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = unique_name(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
