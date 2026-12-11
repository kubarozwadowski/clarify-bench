import copy
import unittest
from implementation import feature_flag

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['new', []], False)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = feature_flag(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
