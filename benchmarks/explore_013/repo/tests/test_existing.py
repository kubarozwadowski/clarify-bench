import copy
import unittest
from implementation import timeout_for

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, 'api'], 15)]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = timeout_for(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
