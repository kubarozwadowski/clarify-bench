import copy
import unittest
from implementation import active_key

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 0], None)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = active_key(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
