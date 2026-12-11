import copy
import unittest
from implementation import sparse_update

class Checks(unittest.TestCase):
    def test_cases(self):
        cases = [([{}, []], {})]
        for args, expected in cases:
            with self.subTest(args=args):
                original = copy.deepcopy(args)
                result = sparse_update(*args)
                self.assertEqual(result, expected)
                self.assertEqual(args, original)
