import copy
import unittest
from implementation import rank_players

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([[]], [])]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = rank_players(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
