import copy
import unittest
from implementation import apply_patch

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, {}], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = apply_patch(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
