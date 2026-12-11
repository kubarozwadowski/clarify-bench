import copy
import unittest
from implementation import snapshot

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[], 3], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = snapshot(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
