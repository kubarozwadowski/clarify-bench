import copy
import unittest
from implementation import permissions_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = permissions_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
