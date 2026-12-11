import copy
import unittest
from implementation import object_path

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['t', []], 'v3/t')]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = object_path(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
