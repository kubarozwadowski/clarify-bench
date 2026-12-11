import copy
import unittest
from implementation import adapt

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [(['1970-01-01T00:00:00Z'], 0)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = adapt(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
