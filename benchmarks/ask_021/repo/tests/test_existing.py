import copy
import unittest
from implementation import contest_ranks

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = contest_ranks(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
